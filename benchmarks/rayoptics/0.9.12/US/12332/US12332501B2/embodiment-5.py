"""Eyepiece, 6 elements, 18.04 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import Conic
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.9  # no value depends on it

ASPHERES = {  # surface: K
    1: (-9.885652,),
    2: (-1.716466,),
    3: (-1.540226,),
    4: (-13.74345,),
    5: (5.999989,),
    6: (-1.486587,),
    7: (0.388889,),
    8: (14.29674,),
    9: (5.449177,),
    10: (-10.36531,),
    11: (-1.998219,),
    12: (0.3190421,),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (34.59, 7.054619, 1.743306),  # 1
    (-18.29531, 4.630236, None),
    (-4.616121, 2.774167, 1.6355),
    (-16.25889, 0.09994897, None),
    (-69.67647, 5.616324, 1.6779),  # 5
    (-16.56895, 0.09991853, None),
    (18.04335, 7.868655, 1.743306),
    (-62.99835, 0.318712, None),
    (39.88752, 2.149302, 1.6355),
    (20.19475, 0.09999348, None),  # 10
    (14.84772, 2.805663, 1.534984),
    (15.05697, 4.872395, None),  # 12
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
