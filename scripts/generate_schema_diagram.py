"""Draw a simple movie analytics star schema."""
from pathlib import Path
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
ROOT = Path(__file__).resolve().parents[1]

def main():
    fig, ax = plt.subplots(figsize=(11, 6)); ax.set_xlim(0, 11); ax.set_ylim(0, 6); ax.axis("off")
    boxes = [("DIM_DATE", 0.5, 3.7, "date_key (PK)\nrelease_date\nyear, month, quarter"), ("DIM_GENRE", 7.8, 3.7, "genre_key (PK)\ngenre_name\ncategory"), ("DIM_MOVIE", 0.5, .7, "movie_key (PK)\nmovie_id, title\nruntime, rating"), ("FACT_MOVIE", 4.1, 2.0, "movie_key (FK)\ndate_key (FK)\ngenre_key (FK)\nbudget, gross, votes"), ("DIM_MARKET", 7.8, .7, "market_key (PK)\nmarket_name\nregion")]
    for title, x, y, body in boxes:
        rect = FancyBboxPatch((x,y),2.7,1.5,boxstyle="round,pad=0.08",fc="#e8f1fb" if title!="FACT_MOVIE" else "#fce8d5",ec="#315b7d",lw=1.5)
        ax.add_patch(rect); ax.text(x+1.35,y+1.12,title,ha="center",weight="bold",fontsize=11); ax.text(x+1.35,y+.58,body,ha="center",va="center",fontsize=9)
    for start,end in [((3.2,4.2),(4.1,3.1)),((7.8,4.2),(6.8,3.1)),((3.2,1.45),(4.1,2.45)),((7.8,1.45),(6.8,2.45))]: ax.annotate("",xy=end,xytext=start,arrowprops=dict(arrowstyle="->",lw=1.5,color="#596b78"))
    ax.set_title("Movie ratings and box office analysis – star schema",fontsize=15,pad=15)
    fig.tight_layout(); (ROOT/"docs").mkdir(exist_ok=True); fig.savefig(ROOT/"docs"/"star_schema.png",dpi=170,bbox_inches="tight")
if __name__=="__main__": main()
