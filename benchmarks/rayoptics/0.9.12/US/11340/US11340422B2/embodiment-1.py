"""Miniature camera lens, 6 elements, 3.245 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.68938, -0.064617, -0.0047449, -0.08173, 0.037558, 0.011412, -0.022566, 0.00094587),
    2: (1.5976, -0.0075025, 0.021031, -0.2388, -0.075386, 0.2383, 0.20068, -0.35109),
    3: (1.2719, 0.040942, 0.067309, -0.23355, -0.11706, 0.18333, 0.26331, -0.41713),
    4: (0.0, -0.10692, 0.048243, -0.15815, 0.025027, 0.059227, -0.099217, 0.045603),
    5: (-5.142, -0.11388, -0.044578, -0.088465, -0.01664, 0.086879, 0.10359, -0.046544),
    6: (3.3408, -0.048269, -0.083266, -0.0078549, 0.04378, 0.0054034, -0.011815, 0.0024651),
    7: (0.0, -0.12264, 0.033361, 0.02178, -0.022188, -0.0036283, 0.082201, -0.073116),
    8: (1.4353, -0.12991, 0.047488, 0.023949, 0.0080813, 0.0098211, 0.0049886, 0.00011976),
    9: (-5.8074, -0.028277, -0.0044119, 0.0058893, 0.00031685, -0.0038124, -0.0017303, -8.2154e-05),
    10: (-5.2347, 0.038957, -0.018125, -0.0010484, 0.0003927, 0.00019968, 5.3293e-05, -3.1648e-05),
    11: (-7.1725, -0.073572, 0.011164, 0.00011823, -4.734e-05, -5.3865e-06, -2.0513e-06, 3.3368e-07),
    12: (-4.4804, -0.038876, 0.0067548, -0.00094096, 5.4282e-05, -4.716e-07, -7.8589e-08, 6.4904e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.996, 0.22, 1.5445),  # 1
    (2.264, 0.035, None),
    (2.348, 0.424, 1.5445),
    (10.024, 0.171, None),
    (3.068, 0.23, 1.6613),  # 5
    (3.084, 0.324, None),
    (-4.892, 0.431, 1.5352),
    (-1.993, 0.196, None),
    (-0.764, 0.295, 1.6713),
    (-1.21, 0.039, None),  # 10
    (1.041, 0.883, 1.5352),
    (1.104, 0.942, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.1, None),  # 14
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
