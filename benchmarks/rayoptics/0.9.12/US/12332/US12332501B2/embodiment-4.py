"""Headset eyepiece, 6 elements, 15.87 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import Conic
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.79  # no value depends on it

ASPHERES = {  # surface: K
    2: (-9.534987,),
    3: (0.6623671,),
    4: (-1.578825,),
    5: (-38.33472,),
    6: (0.22223,),
    7: (-1.444129,),
    8: (0.3683406,),
    9: (-1559.711,),
    10: (-2.2797,),
    11: (-2.387286,),
    12: (-1.179926,),
    13: (0.08420257,),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 13.1, None),  # 1
    (30.68126, 5.935817, 1.788),
    (-28.98167, 2.113071, None),
    (-6.790489, 1.999997, 1.63278),
    (-23.50787, 0.1000008, None),  # 5
    (-49.89426, 4.129826, 1.883),
    (-13.11922, 0.09998696, None),
    (16.51443, 6.476413, 1.80279),
    (112.2519, 0.514182, None),
    (53.70569, 2.000009, 1.66059),  # 10
    (10.55577, 0.6134579, None),
    (14.01979, 2.415996, 1.53498),
    (11.92243, 4.218798, None),  # 13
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
