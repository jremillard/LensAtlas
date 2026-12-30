"""Miniature camera lens, 6 elements, 4.12 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.011162, -0.0054259, 0.022173, -0.053259, -0.0071276, 0.07164, -0.078642, 0.0),
    2: (3.0, -0.037652, 0.0069646, -0.076244, -0.013402, 0.046237, -0.020606, 0.0),
    4: (-26.513, -0.013367, 0.13406, -0.087537, -0.116, 0.2175, -0.069879, 0.0),
    5: (-1.0, 0.055187, 0.11768, 0.031339, -0.19481, 0.24552, -0.063054, 0.0),
    6: (1.8435, -0.18003, 0.024336, 0.0054633, -0.098192, 0.04112, 0.0010693, 0.0),
    7: (-2.0276, -0.095362, -0.01183, -0.036136, -0.0087587, 0.01043, -0.0012422, 0.0),
    8: (2.5807, -0.1281, 0.015793, 0.019166, -0.055433, -0.021938, 0.089848, -0.03901),
    9: (2.8003, -0.20372, 0.074086, -0.0006405, 0.020315, -0.0047235, -0.0027106, 0.00024445),
    10: (-4.7069, -0.083621, -0.132, 0.19544, -0.056592, -0.012995, 0.0044932, 0.00041237),
    11: (-0.58426, 0.065929, -0.056587, 0.018889, 0.010177, -0.0025217, -0.0024691, 0.00070593),
    12: (-30.0, -0.16203, 0.072428, -0.04213, 0.020878, -0.005873, 0.00085372, -5.0213e-05),
    13: (-6.5276, -0.068095, 0.026586, -0.0092689, 0.0023026, -0.0003825, 3.5624e-05, -1.3307e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.505, 0.551, 1.544),  # 1
    (7.877, 0.03, None),
    (0.0, 0.148, None),
    (-3.198, 0.233, 1.64),
    (-33.765, 0.214, None),  # 5
    (2.756, 0.427, 1.544),
    (5.252, 0.381, None),
    (-5.904, 0.474, 1.544),
    (-3.281, 0.247, None),
    (-1.621, 0.293, 1.64),  # 10
    (-1.59, 0.191, None),
    (3.045, 0.796, 1.544),
    (1.322, 0.5, None),
    (0.0, 0.2, 1.517),
    (0.0, 0.328, None),  # 15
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
