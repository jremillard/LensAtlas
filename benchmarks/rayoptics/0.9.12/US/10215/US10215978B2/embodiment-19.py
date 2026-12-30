"""Eyepiece, 4 elements, 18.7 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import Conic
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.93  # no value depends on it

ASPHERES = {  # surface: K
    1: (-2.29,),
    2: (4.26,),
    3: (-1.86,),
    4: (-8.01,),
    5: (-11.62,),
    6: (-2.6,),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (12.86, 5.0, 1.492),  # 1
    (-34.21, 3.2, None),
    (-4.75, 1.2, 1.582),
    (834.45, 1.8, None),
    (13.68, 5.9, 1.492),  # 5
    (-9.64, 0.1, None),
    (16.2, 4.3, 1.744),
    (25.0, 12.3, None),  # 8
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
