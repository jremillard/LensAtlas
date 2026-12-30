"""Wide-angle lens, 7 elements, 4.001 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 550.0  # nm
STOP = 7
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    3: (47.73, 0.001649, -7.549e-05, 4.888e-06, -3.294e-07, 1.819e-08, -7.317e-10, 1.842e-11, -2.525e-13, 1.511e-15),
    4: (-2.141, 0.009888, -0.001439, 0.0006679, -0.0002197, 5.573e-05, -9.219e-06, 8.747e-07, -4.377e-08, 9.327e-10),
    5: (0.4227, 0.003261, -0.001287, 0.0003672, -8.35e-05, 2.017e-05, -3.84e-06, 4.129e-07, -2.12e-08, 4.443e-10),
    6: (-8725.0, -0.008435, -0.0009304, 0.005099, -0.005158, 0.0031, -0.00113, 0.0002435, -2.819e-05, 1.348e-06),
    7: (-3.076, -0.01016, -0.0002357, 0.0014, -0.001335, 0.000589, -0.000117, 1.558e-05, 9.958e-07, -2.298e-06),
    8: (-14.01, -0.03129, 0.01044, -0.003856, 0.001046, -0.00017, 1.092e-05, -6.447e-07, 6.774e-08, 8.812e-08),
    9: (76.57, -0.02641, 0.008197, -0.003218, 0.001074, -0.0002898, 5.89e-05, -8.113e-06, 6.902e-07, -3.085e-08),
    10: (-5.703, -0.004911, 0.00172, -0.000446, 7.246e-05, -9.247e-06, 9.288e-07, -6.405e-08, 3.35e-09, -3.42e-10),
    11: (1583000.0, -0.007821, 0.003268, -0.001175, 0.0003425, -6.857e-05, 8.951e-06, -7.345e-07, 3.336e-08, -6.739e-10),
    12: (-27.13, -0.01392, 0.003372, -0.0007398, 0.0001339, -1.632e-05, 1.402e-06, -8.357e-08, 2.818e-09, -3.263e-11),
    13: (-23.55, -0.02207, 0.0004818, 0.0003358, -6.301e-05, 6.13e-06, -3.562e-07, 1.229e-08, -2.32e-10, 1.848e-12),
    14: (-4.821, -0.01683, 0.002199, -0.0002145, 1.464e-05, -7.028e-07, 2.268e-08, -4.654e-10, 5.502e-12, -2.74e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (19.054, 1.222, 1.6385),  # 1
    (6.268, 6.478, None),
    (-36.621, 4.399, 1.661),
    (8.317, 0.392, None),
    (3.999, 2.824, 1.6153),  # 5
    (-95.225, 0.529, None),
    (6.416, 1.456, 1.6192),
    (-4.48, 0.058, None),
    (40.043, 0.694, 1.661),
    (3.808, 0.755, None),  # 10
    (-3004.57, 1.229, 1.5346),
    (-10.626, 1.479, None),
    (5.678, 0.881, 1.6153),
    (2.908, 0.601, None),
    (0.0, 0.3, 1.5233),  # 15
    (0.0, 0.523, None),  # 16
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
