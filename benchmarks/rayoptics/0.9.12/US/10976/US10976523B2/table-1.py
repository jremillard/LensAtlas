"""Camera lens, 7 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0651, -0.01022, 0.003567, -0.02014, 0.014214, -0.00248, -0.00571, 0.004281, -0.00124, 0.000137),
    2: (2.6313, 0.009777, -0.07881, 0.10056, -0.20637, 0.26886, -0.19263, 0.077579, -0.01669, 0.0015),
    3: (-99.0, -0.01328, -0.04666, 0.071207, -0.14921, 0.23897, -0.20857, 0.099758, -0.02488, 0.002558),
    4: (-24.5532, -0.02017, -0.04052, 0.076198, -0.13542, 0.24937, -0.28931, 0.18897, -0.06526, 0.009541),
    5: (-1.0517, -0.05868, 0.017225, -0.07443, 0.10228, -0.08489, 0.008832, 0.049761, -0.03543, 0.007801),
    6: (16.9241, -0.01295, -0.0686, 0.19685, -0.72608, 1.4488, -1.7213, 1.228, -0.48156, 0.079666),
    7: (12.7776, 0.063019, -0.60066, 1.2894, -1.4439, 0.30043, 1.3348, -1.6597, 0.81033, -0.15006),
    8: (36.5439, 0.23723, -1.1726, 2.4599, -3.3477, 2.9952, -1.6375, 0.50393, -0.07523, 0.003517),
    9: (5.9487, 0.16497, -0.53239, 0.84821, -0.94246, 0.68516, -0.30589, 0.075012, -0.00718, -0.00023),
    10: (-98.5346, 0.01968, -0.03027, 0.040024, -0.0642, 0.053165, -0.02497, 0.007003, -0.00111, 7.67e-05),
    11: (-23.5967, -0.04648, 0.060779, -0.20016, 0.22503, -0.13679, 0.048906, -0.01004, 0.001073, -4.5e-05),
    12: (-12.5163, 0.15596, -0.1183, -0.03025, 0.051385, -0.01259, -0.00306, 0.002012, -0.00035, 2.14e-05),
    13: (-0.0471, 0.10493, -0.01852, -0.20657, 0.24725, -0.13209, 0.039137, -0.00665, 0.000606, -2.3e-05),
    14: (-31.1087, 0.051371, -0.14214, 0.10463, -0.04105, 0.009422, -0.00128, 9.75e-05, -3.6e-06, 3.65e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.8964, 0.6777, 1.55),  # 1
    (5.0816, 0.1, None),
    (9.5706, 0.2013, 1.67),
    (3.3512, 0.2021, None),
    (2.0219, 0.4382, 1.55),  # 5
    (6.9822, 0.5378, None),
    (-5.0548, 0.2043, 1.65),
    (-9.367, 0.1006, None),
    (5.3798, 0.4553, 1.55),
    (3.925, 0.2032, None),  # 10
    (3.1807, 0.6092, 1.65),
    (-5.0886, 0.2519, None),
    (-2.7564, 0.2, 1.54),
    (2.6278, 0.7719, None),  # 14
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["bf"] = focus(lens)
print(json.dumps(out))
