"""Eyepiece, 6 elements, 17.8 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import Conic
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.89  # no value depends on it

ASPHERES = {  # surface: K
    1: (-7.231918,),
    2: (-1.701368,),
    3: (-1.542666,),
    4: (-13.32712,),
    5: (6.513956,),
    6: (-1.563014,),
    7: (0.4344087,),
    8: (19.6337,),
    9: (3.7448,),
    10: (-2.896659,),
    11: (-1.423038,),
    12: (0.2340736,),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (32.4305, 6.533362, 1.774002),  # 1
    (-17.36203, 3.247612, None),
    (-5.269202, 2.197733, 1.761822),
    (-16.77116, 0.3460343, None),
    (-59.18699, 4.981971, 1.740999),  # 5
    (-15.00258, 0.1000001, None),
    (17.76288, 6.939857, 1.802793),
    (-97.6503, 0.4864206, None),
    (40.38309, 1.999998, 1.6355),
    (11.8288, 0.8972701, None),  # 10
    (13.50463, 2.726281, 1.589128),
    (12.86075, 4.563863, None),  # 12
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
