"""Miniature camera lens, 6 elements, 3.648 mm, f/1.79. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.47969, -0.00094796, 0.0018183, 0.0034252, -0.02887, 0.063063, -0.071525, 0.046192, -0.015544, 0.0020592),
    2: (2.8442, -0.036487, -0.044289, 0.29513, -1.3071, 3.0682, -4.2134, 3.3546, -1.4292, 0.25126),
    3: (6.2263, -0.13122, 0.15058, -0.37084, 0.49444, -0.30408, -0.056626, 0.18653, -0.090308, 0.013993),
    4: (0.37411, -0.27599, 0.63109, -1.6213, 3.1311, -4.4435, 4.4531, -2.9391, 1.1297, -0.18926),
    5: (2.8644, -0.24374, 0.5683, -1.4883, 2.8666, -4.0491, 3.9571, -2.4978, 0.90383, -0.14115),
    6: (24.468, -0.31312, 0.51753, -0.58008, 0.24065, 0.33886, -0.65065, 0.49307, -0.18746, 0.029401),
    7: (-0.34644, -0.2316, 0.341, -0.38078, 0.31159, -0.18797, 0.080598, -0.023112, 0.0039794, -0.00031184),
    8: (0.43801, 0.030547, -0.15483, 0.30287, -0.34387, 0.24538, -0.11227, 0.031751, -0.0049878, 0.00032589),
    9: (-19.916, 0.025607, -0.067089, 0.049938, -0.035174, 0.018077, -0.0060591, 0.0011666, -0.00011509, 4.4965e-06),
    10: (9.3925, 0.088816, -0.090636, 0.052168, -0.021395, 0.0060939, -0.0011518, 0.0001356, -8.901e-06, 2.4535e-07),
    11: (-0.73451, -0.17055, 0.028843, 0.015408, -0.0098237, 0.0025917, -0.00038935, 3.4402e-05, -1.6636e-06, 3.3958e-08),
    12: (-0.88425, -0.23357, 0.091825, -0.027897, 0.00609, -0.00093996, 9.7879e-05, -6.3637e-06, 2.281e-07, -3.3991e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.004, 0.551, 1.5444),  # 1
    (2.453, 0.26, None),
    (6.412, 0.25, 1.67),
    (2.431, 0.035, None),
    (2.517, 0.764, 1.5444),  # 5
    (-6.853, 0.093, None),
    (1.818, 0.36, 1.615),
    (2.363, 0.714, None),
    (5.786, 0.78, 1.5444),
    (8.968, 0.479, None),  # 10
    (2.417, 0.266, 1.5346),
    (1.254, 0.463, None),
    (0.0, 0.11, 1.5168),
    (0.0, 0.003, None),  # 14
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
