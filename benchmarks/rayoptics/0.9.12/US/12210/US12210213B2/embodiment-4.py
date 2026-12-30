"""Miniature camera lens, 6 elements, 3.69 mm, f/1.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-30.6218, 0.0066901, 0.002891, -0.00091109, -0.00047394, 0.0005084, -0.00019121, 3.5952e-05, -3.24e-06, 1.0291e-07),
    2: (-43.375, -0.0022293, 0.021135, -0.019322, 0.012285, -0.0056901, 0.001953, -0.0004809, 7.4388e-05, -5.2073e-06),
    3: (-1.0643, -0.0088495, -0.0069466, 0.060337, -0.1409, 0.19447, -0.17159, 0.095346, -0.030456, 0.0043253),
    4: (-24.4455, 0.024857, 0.003743, -0.1341, 0.50193, -1.0449, 1.3135, -0.97368, 0.38986, -0.063823),
    6: (99.0, -0.037303, -0.0078092, -0.047377, 0.13668, -0.24802, 0.26979, -0.18214, 0.071735, -0.012757),
    7: (10.7321, -0.043914, -0.020292, 0.074007, -0.23101, 0.40617, -0.41979, 0.25244, -0.081138, 0.010658),
    8: (10.2268, -0.16363, 0.16453, -0.44855, 0.82757, -1.0028, 0.80221, -0.39702, 0.10925, -0.012812),
    9: (-99.0, -0.14268, 0.16013, -0.20698, 0.18153, -0.10336, 0.038705, -0.0090509, 0.0011761, -6.389e-05),
    10: (8.5598, -0.013796, 0.040858, -0.021619, -0.015162, 0.024196, -0.01314, 0.0037107, -0.00054212, 3.2277e-05),
    11: (-2.3229, 0.026785, -0.057486, 0.045636, -0.022788, 0.007771, -0.0017456, 0.00025507, -2.3068e-05, 9.9721e-07),
    12: (-14.7973, -0.013084, -0.014852, 0.0068093, -0.0014022, 0.00017365, -1.3715e-05, 6.7744e-07, -1.9056e-08, 2.3224e-10),
    13: (-3.7329, -0.034602, 0.0077204, -0.0015435, 0.00025295, -3.1976e-05, 2.8241e-06, -1.5675e-07, 4.8314e-09, -6.2832e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-4.2518, 0.4561, 1.68),  # 1
    (-4.5869, 0.012, None),
    (2.0095, 0.5367, 1.55),
    (3.4623, 0.2173, None),
    (0.0, 0.2374, None),  # 5
    (-131.7011, 0.4887, 1.55),
    (-4.4471, 0.5631, None),
    (-6.1799, 0.3348, 1.68),
    (28.0024, 0.2558, None),
    (-6.4102, 1.1205, 1.55),  # 10
    (-1.0608, 0.01, None),
    (1.6954, 0.5, 1.54),
    (0.7208, 0.874, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.5077, None),  # 15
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
