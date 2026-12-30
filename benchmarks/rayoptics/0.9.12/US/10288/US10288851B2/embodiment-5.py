"""Infrared lens, 4 elements, 1.651 mm, f/1.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.082  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.49794, 0.37382, -6.1104, 43.667, -160.44, 289.76, -204.98),
    4: (45.837, 0.093176, -1.6832, 8.4702, -20.927, 26.672, -13.993),
    5: (4.0891, -0.26968, -3.7222, 20.99, -55.783, 76.743, -39.035),
    6: (-0.79266, -0.34358, 1.3373, -2.7419, 9.887, -20.163, 13.57),
    7: (-0.35274, 0.41874, -0.12544, 5.201, -13.963, 14.766, -5.8032),
    8: (-1.6196, 0.41944, -1.552, 2.5617, -2.4637, 1.9134, -0.72651),
    9: (-15.59, -0.11231, -1.0772, 1.8161, -1.1938, 0.37337, -0.046883),
    10: (-3.9414, -0.24454, -0.0083701, 0.18965, -0.21312, 0.097222, -0.015721),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.088, None),  # 1
    (0.0, -0.088, None),
    (1.296, 0.415, 1.5275),
    (8.276, 0.303, None),
    (-1.911, 0.531, 1.6157),  # 5
    (-0.714, 0.034, None),
    (-0.773, 0.388, 1.5275),
    (-0.786, 0.031, None),
    (0.913, 0.301, 1.5275),
    (0.496, 0.716, None),  # 10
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
