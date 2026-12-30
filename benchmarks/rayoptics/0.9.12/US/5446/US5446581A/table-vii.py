"""Wide-angle infrared lens with a cold stop, f = 6 mm, F/1, field 170 degrees. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import Conic
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.3  # no value depends on it

ASPHERES = {  # surface: K
    3: (7.924001,),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (122.24468, 2.5, 3.425406),  # 1
    (36.29113, 56.0, None),
    (-76.15656, 3.0, 3.425406),
    (-65.17392, 33.0, None),
    (-71.96637, 3.5, 3.425406),  # 5
    (-53.16908, 9.0, None),
    (33.25649, 3.5, 3.425406),
    (51.89328, 5.0, None),
    (0.0, 2.0, 1.675244),
    (0.0, 17.109679, None),  # 10
]


def build(table, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if i in ASPHERES:
            sm.ifcs[sm.cur_surface].profile = Conic(r=radius, cc=ASPHERES[i][0])
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = None  # this program cannot calculate it
print(json.dumps(out))
