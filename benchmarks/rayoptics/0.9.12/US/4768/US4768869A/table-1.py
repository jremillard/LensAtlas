"""Catadioptric telescope with 100 m focal length, F/80. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import Conic
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K
    1: (-1.0,),
    2: (-1.0,),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-3750.0, -1757.8125, "mirror"),  # 1
    (-234.375, 1757.8125, "mirror"),
    (0.0, 2638.5, None),
    (406.054687, 14.0625, 1.435),
    (-451.523438, 2.285156, None),  # 5
    (-434.121094, 7.792969, 1.65426),
    (-5462.285156, 600.878906, None),
    (126.972656, 12.480469, 1.435),
    (-270.820312, 2.402344, None),
    (-504.375, 7.03125, 1.65426),  # 10
    (534.609375, 123.046875, None),
    (-60.410156, 4.6875, 1.65426),
    (-72.714844, 161.5, None),
    (0.0, 35.9, None),
    (30.576, 3.1122, 1.65426),  # 15
    (24.8794, 9.1637, None),
    (20.5751, 3.89025, 1.435),
    (-51.76535, 0.9646, None),
    (88.1062, 3.1122, 1.65426),
    (13.8957, 1.1466, None),  # 20
    (15.77485, 3.89025, 1.435),
    (-55.3371, 510.7644, None),  # 22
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
        glass = ["REFL"] if index == "mirror" else [index] if index else []
        sm.add_surface([radius, thickness, *glass])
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
# The patent leaves out the minus sign.
out["f"] = abs(focal_length(lens))
print(json.dumps(out))
