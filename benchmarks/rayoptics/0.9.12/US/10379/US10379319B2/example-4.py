"""Zoom lens, 17 elements, 15.45 to 33.95 mm, f/2.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 0.77  # no value depends on it

POSITIONS = {  # d8, d17, d22, d28, d30
    1: (32.66, 1.5, 7.19, 3.889, 18.066916),
    2: (9.394, 5.658, 3.032, 19.76, 18.070112),
    3: (0.5, 7.19, 1.5, 34.93, 18.058644),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0745, -1.57852e-06, 2.55869e-09, -1.24755e-12, 2.99043e-16),
    2: (-0.7175, -5.25879e-06, 2.99379e-09, -1.07006e-13, 2.38338e-15),
    9: (0.0, -3.4438e-06, 6.36234e-10, 0.0, 0.0),
    21: (-0.4023, -1.14555e-08, -6.90561e-09, 2.24606e-11, -2.11799e-15),
    25: (0.0, 8.46457e-06, -1.83245e-09, 1.13124e-11, -6.67256e-14),
    29: (0.0, 1.35371e-05, -4.85133e-08, 1.04081e-10, -9.31604e-14),
    30: (0.0, 2.00382e-05, -5.78531e-08, 1.07159e-10, -8.91147e-14),
}  # fmt: skip


def rows(d8, d17, d22, d28, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (84.32721, 2.0, 1.8208),  # 1
        (22.4225, 6.533, None),
        (40.43903, 2.0, 1.90043),
        (22.79897, 18.443, None),
        (-36.72174, 2.0, 1.49782),  # 5
        (108.66132, 0.15, None),
        (86.07473, 6.091, 2.001),
        (-113.52466, d8, None),
        (56.20536, 8.334, 1.58313),
        (-34.82724, 1.5, 1.62896),  # 10
        (-62.67282, 0.15, None),
        (1521.9169, 1.5, 1.51742),
        (63.48881, 6.126, None),
        (32.18721, 1.5, 1.83207),
        (23.97842, 11.952, 1.48749),  # 15
        (-42.36534, 1.5, 1.79889),
        (-64.06791, d17, None),
        (0.0, 4.0, None),
        (-402.90754, 1.5, 1.744),
        (29.51707, 4.016, 1.80244),  # 20
        (67.51202, 1.0, None),
        (0.0, d22, None),
        (30.01453, 8.025, 1.49782),
        (-48.32228, 1.5, 1.88202),
        (-80.74589, 0.15, None),  # 25
        (73.99805, 1.5, 1.90043),
        (19.28578, 8.991, 1.49782),
        (131.61654, d28, None),
        (-135.0, 5.02, 1.7725),
        (-45.9044, d30, None),  # 30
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
