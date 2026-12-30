"""Zoom lens, 23 elements, 7.88 to 174.141 mm, f/1.85 to 2.63. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 26
EPD = 0.39  # no value depends on it

POSITIONS = {  # d12, d19, d22, d25, d31
    1: (1.135, 0.657, 69.393, 9.186, 32.78),
    2: (48.048, 3.054, 8.344, 13.026, 40.679),
    3: (65.918, 0.286, 2.587, 2.087, 42.272),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    3: (0.0, -2.7088112e-07, 8.408108e-10, -2.1558352e-12, 3.3033945e-15, -3.1994957e-18, 1.9687357e-21, -7.4522783e-25, 1.5802652e-28, -1.4348776e-32),
    11: (0.0, 8.6195898e-08, -5.3096656e-10, 1.4072359e-12, -2.2955408e-15, 2.3772788e-18, -1.5654736e-21, 6.2026508e-25, -1.2695111e-28, 8.3529995e-33),
    13: (0.0, 2.4539169e-06, -2.7230169e-08, 4.7911782e-10, -7.956447e-12, 1.0289046e-13, -8.8507685e-16, 4.6071065e-18, -1.3078324e-20, 1.5517302e-23),
    25: (0.0, 2.0740789e-06, -1.6500349e-07, 7.1697692e-09, -1.8667418e-10, 3.0344013e-12, -3.103591e-14, 1.9396811e-16, -6.7635354e-19, 1.0080293e-21),
}  # fmt: skip


def rows(d12, d19, d22, d25, d31):
    """Surfaces 1 to 45: radius (0 is flat), thickness, index."""
    return [
        (-240.25167, 2.0, 1.8061),  # 1
        (169.87028, 4.254, None),
        (269.30524, 13.458, 1.437),
        (-161.30887, 0.12, None),
        (18447.86359, 6.699, 1.43387),  # 5
        (-204.17917, 9.919, None),
        (109.5952, 5.605, 1.43387),
        (212.78561, 0.162, None),
        (120.87764, 13.801, 1.43387),
        (-188.62332, 0.162, None),  # 10
        (72.67343, 4.233, 1.804),
        (109.82011, d12, None),
        (165.65756, 0.8, 2.001),
        (19.42359, 5.062, None),
        (-77.73338, 0.8, 1.90043),  # 15
        (65.7008, 1.325, None),
        (-305.64252, 6.63, 1.89286),
        (-14.67054, 1.0, 1.90043),
        (-3642.75074, d19, None),
        (49.86597, 4.366, 1.6025),  # 20
        (-45.46259, 1.0, 1.67101),
        (-115.88465, d22, None),
        (-28.76871, 1.173, 1.78814),
        (40.96821, 2.906, 1.89286),
        (-620.90513, d25, None),  # 25
        (0.0, 2.074, None),
        (33053.85083, 4.183, 1.91082),
        (-45.63857, 2.053, None),
        (73.56575, 6.964, 1.53165),
        (-35.51276, 0.8, 2.0),  # 30
        (-119.464, d31, None),
        (350.84398, 4.371, 1.54223),
        (-44.80815, 0.178, None),
        (60.90289, 5.19, 1.53337),
        (-45.52387, 0.8, 1.95375),  # 35
        (50.43866, 0.797, None),
        (64.3282, 6.404, 1.62489),
        (-28.10641, 0.905, 1.91082),
        (-145.26797, 1.239, None),
        (90.28889, 9.774, 1.75213),  # 40
        (-68.30829, 0.3, None),
        (0.0, 1.32, 1.51633),
        (0.0, 33.0, 1.60859),
        (0.0, 13.2, 1.51633),
        (0.0, 11.017, None),  # 45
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
