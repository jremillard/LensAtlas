"""Miniature camera lens, 6 elements, 3.681 mm, f/1.689. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    1: (-0.455, -0.002, 0.046, -0.093, 0.085, -0.04, -0.003, 0.009, -0.005),
    2: (0.762, -0.012, -0.013, 0.075, -0.095, -0.031, 0.088, -0.036, 0.001),
    3: (0.721, -0.037, 0.041, 0.044, -0.031, -0.05, 0.029, 0.05, -0.033),
    4: (-0.994, -0.005, -0.009, 0.062, 0.05, -0.049, -0.062, -0.062, 0.212),
    5: (-0.995, -0.02, -0.155, 0.232, -0.31, 0.14, 0.053, 0.053, 0.025),
    6: (1.0, -0.025, 0.339, -2.561, 8.395, -16.736, 19.845, -12.853, 3.541),
    7: (0.453, -0.044, 0.005, -0.012, -0.05, -0.05, 0.046, -0.003, -0.001),
    8: (-0.291, 0.059, -0.53, 0.937, -0.906, 0.443, -0.069, -0.017, 0.005),
    9: (42.178, 0.406, -0.977, 1.1, -0.8, 0.3, -0.02, -0.017, 0.003),
    10: (-49.952, 0.12, -0.1, -0.063, 0.118, -0.078, 0.029, -0.006, 0.0),
    11: (-2.056, -0.464, 0.386, -0.259, 0.13, -0.039, 0.007, -0.001, 0.0),
    12: (-0.828, -0.406, 0.278, -0.168, 0.07, -0.019, 0.003, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.5231, 0.6814, 1.546),  # 1
    (57.5948, 0.025, None),
    (5.6996, 0.24, 1.667),
    (2.3921, 0.3236, None),
    (19.5991, 0.3733, 1.546),  # 5
    (-15.2153, 0.2096, None),
    (-20.7675, 0.27, 1.656),
    (14.4658, 0.1645, None),
    (352.6032, 0.5212, 1.644),
    (60.2537, 0.025, None),  # 10
    (1.4487, 0.6191, 1.536),
    (1.2505, 0.1973, None),
    (0.0, 0.21, 1.518),
    (0.0, 0.62, None),  # 14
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
