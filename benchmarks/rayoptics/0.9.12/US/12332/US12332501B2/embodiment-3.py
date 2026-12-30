"""Eyepiece, 6 elements, 18.3 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import Conic
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.92  # no value depends on it

ASPHERES = {  # surface: K
    1: (-5.588363,),
    2: (-1.630976,),
    3: (-1.475402,),
    4: (-18.12652,),
    5: (5.858847,),
    6: (-1.556961,),
    7: (0.4642134,),
    8: (-283.9893,),
    9: (4.960968,),
    10: (-3.602109,),
    11: (-1.508776,),
    12: (0.2016295,),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (26.87253, 6.460155, 1.774002),  # 1
    (-22.85204, 3.129491, None),
    (-6.22714, 2.264785, 1.761822),
    (-20.218, 0.9231806, None),
    (-57.02859, 5.156383, 1.740999),  # 5
    (-13.29786, 0.09999844, None),
    (18.22608, 6.305331, 1.774002),
    (-428.7882, 0.5136817, None),
    (46.02049, 1.999998, 1.6355),
    (10.85231, 0.4075988, None),  # 10
    (12.90032, 2.578722, 1.568883),
    (12.25513, 5.031843, None),  # 12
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
