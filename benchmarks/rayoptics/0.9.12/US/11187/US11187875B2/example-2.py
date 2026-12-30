"""Miniature camera lens, 6 elements, 4.11 mm, f/1.97. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    1: (-0.332, -0.002, 0.063, -0.177, 0.233, -0.129, -0.026, 0.026, 0.0),
    2: (0.979, -0.051, -0.082, 0.272, -0.546, 0.586, -0.293, 0.048, 0.0),
    3: (-0.947, -0.006, -0.068, 0.443, -0.89, 0.925, -0.37, 0.027, 0.0),
    4: (1.0, 0.018, 0.16, -0.629, 1.928, -3.155, 2.573, -0.69, 0.0),
    5: (-1.0, -0.095, 0.281, -1.863, 5.673, -9.587, 8.297, -2.718, 0.0),
    6: (0.0, -0.052, -0.083, 0.351, -1.336, 2.496, -2.374, 0.97, 0.0),
    7: (0.953, -0.11, -0.157, 0.412, -0.139, -1.346, 2.52, -1.865, 0.514),
    8: (13.443, -0.086, -0.271, 0.748, -1.007, 0.731, -0.266, 0.038, 0.0),
    9: (2.121, 0.084, -0.383, 0.485, -0.38, 0.16, -0.031, 0.002, 0.0),
    10: (-14.908, -0.101, 0.027, 0.012, -0.019, 0.009, -0.002, 0.0, 0.0),
    11: (-2.967, -0.429, 0.254, -0.081, 0.02, -0.002, 0.0, 0.0, 0.0),
    12: (-1.009, -0.322, 0.189, -0.082, 0.02, -0.005, 0.001, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.4403, 0.6343, 1.546),  # 1
    (6.025, 0.0519, None),
    (31.3219, 0.23, 1.667),
    (5.6099, 0.2121, None),
    (6.3042, 0.3033, 1.546),  # 5
    (11.4156, 0.3198, None),
    (-100.0127, 0.26, 1.667),
    (15.541, 0.3349, None),
    (12.3924, 0.6026, 1.656),
    (5.4387, 0.1, None),  # 10
    (1.5788, 0.5863, 1.536),
    (1.4217, 0.6206, None),
    (0.0, 0.11, 1.518),
    (0.0, 0.288, None),  # 14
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
