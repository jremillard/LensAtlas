"""Zoom lens, 17 elements, 18.54 to 33.95 mm, f/2.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 0.92  # no value depends on it

POSITIONS = {  # d8, d17, d22, d28, d30
    1: (22.618, 3.5, 4.734, 5.273, 18.156766),
    2: (9.438, 5.288, 2.946, 15.525, 18.236682),
    3: (0.5, 6.734, 1.5, 29.215, 18.358618),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.9719, -3.80899e-06, 3.65826e-09, -2.38771e-12, 7.43869e-16),
    2: (-0.9118, -1.21936e-06, 2.60285e-09, 9.42881e-13, 3.2223e-15),
    9: (0.0, -3.25645e-06, 5.35394e-10, 0.0, 0.0),
    21: (-0.5403, -1.02727e-06, -1.01707e-08, 9.24484e-11, -2.4057e-13),
    25: (0.0, 9.28617e-06, 1.98222e-09, 3.47233e-11, -1.62414e-13),
    29: (0.0, 8.29178e-06, -3.50865e-08, 1.26307e-10, -1.6007e-13),
    30: (0.0, 1.30379e-05, -4.40208e-08, 1.33306e-10, -1.56261e-13),
}  # fmt: skip


def rows(d8, d17, d22, d28, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (64.13853, 2.0, 1.8208),  # 1
        (20.52237, 7.45, None),
        (42.79628, 2.0, 1.843),
        (23.01367, 14.005, None),
        (-42.12649, 2.0, 1.49782),  # 5
        (60.80104, 0.15, None),
        (55.48158, 6.486, 2.001),
        (-197.93506, d8, None),
        (46.12318, 12.702, 1.58313),
        (-26.66064, 1.5, 1.61772),  # 10
        (-71.59323, 0.15, None),
        (68.7253, 1.5, 1.51742),
        (35.19343, 8.395, None),
        (27.39712, 1.5, 1.84666),
        (20.26274, 11.974, 1.48749),  # 15
        (-34.96195, 1.5, 1.8),
        (-55.58525, d17, None),
        (0.0, 4.0, None),
        (-144.55027, 1.5, 1.744),
        (20.23731, 4.012, 1.80244),  # 20
        (40.54944, 1.0, None),
        (0.0, d22, None),
        (29.62933, 6.997, 1.49782),
        (-75.50908, 1.5, 1.88202),
        (-112.41227, 0.15, None),  # 25
        (34.10106, 1.5, 1.90043),
        (19.08383, 7.811, 1.49782),
        (56.0339, d28, None),
        (-135.0, 4.569, 1.7725),
        (-51.50452, d30, None),  # 30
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
