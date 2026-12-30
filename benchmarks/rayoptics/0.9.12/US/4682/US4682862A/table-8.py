"""Projection lens for a television tube, 98.82 mm, F/1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -4.429e-07, -2.2e-10, -3.848e-14, 4.231e-18, 1.711e-21, 9.494e-26),
    2: (0.0, -1.855e-07, -2.64e-10, -1.504e-14, 1.099e-17, 8.605e-22, 5.953e-27),
    5: (-1.0, 4.228e-08, -3.414e-10, 3.82e-14, 2.441e-17, -2.225e-22, -5.386e-24),
    6: (0.0, 2.867e-07, -2.947e-10, -6.147e-15, 3.124e-17, 8.326e-21, -3.545e-24),
    7: (0.0, -2.38e-07, -4.064e-10, -1.984e-13, 8.141e-17, 4.93e-20, -1.849e-24),
    8: (0.01, 6.554e-08, -1.887e-10, -2.269e-13, 3.254e-17, 5.569e-20, -9.428e-24),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (89.286, 13.465, 1.492),  # 1
    (128.606, 42.13, None),
    (79.674, 25.0, 1.589),
    (-196.859, 0.129, None),
    (140.851, 9.618, 1.492),  # 5
    (102.345, 17.426, None),
    (2062.61, 13.465, 1.492),
    (-591.273, 34.784, None),
    (-45.51, 6.0, 1.527),
    (-52.168, 7.0, 1.412),  # 10
    (0.0, 0.0, None),  # 11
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
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
