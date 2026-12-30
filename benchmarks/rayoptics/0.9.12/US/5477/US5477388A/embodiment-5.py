"""Wide-angle lens, 10 elements, 100 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import Conic
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K
    3: (-1.0,),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (765.025, 21.857, 1.7847),  # 1
    (0.0, 5.464, 1.77279),
    (97.48, 105.464, None),
    (191.485, 24.59, 1.77279),
    (81.967, 107.65, 1.60342),  # 5
    (497.718, 1.639, None),
    (157.923, 43.715, 1.62374),
    (-8253.032, 16.393, None),
    (-790.556, 19.672, 1.58913),
    (-55.464, 10.928, 1.74443),  # 10
    (-183.059, 11.475, None),
    (-250.013, 29.508, 1.80518),
    (353.551, 10.928, None),
    (-245.901, 14.754, 1.62041),
    (-98.36, 1.092, None),  # 15
    (398.906, 20.764, 1.62041),
    (-216.742, 201.662, None),  # 17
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
print(json.dumps(out))
