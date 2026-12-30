"""Zoom lens, 16 elements, 10.51 to 107.09 mm, f/3.23 to 5.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.53  # no value depends on it

POSITIONS = {  # d5, d13, d21, d30, d36
    1: (1.3, 22.8076, 6.8746, 7.5, 0.523502),
    2: (11.3308, 8.7822, 3.7358, 25.2555, 0.539962),
    3: (25.6443, 3.0984, 1.4674, 44.5745, 0.565107),
    4: (32.0644, 1.3, 0.5, 47.3513, 0.570688),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-1.7719, 8.3476e-05, -1.6288e-07, 5.076e-10, -9.1348e-12),
    21: (0.6455, -2.7275e-05, -4.4764e-07, 4.5241e-09, -5.444e-11),
    23: (9.3992, 0.0001754, 9.7764e-07, -1.2444e-08, 3.6173e-10),
}  # fmt: skip


def rows(d5, d13, d21, d30, d36):
    """Surfaces 1 to 36: radius (0 is flat), thickness, index."""
    return [
        (57.8179, 1.2, 1.94594),  # 1
        (43.8761, 4.57, 1.497),
        (-395.345, 0.5, None),
        (40.2808, 2.7, 1.6516),
        (83.3619, d5, None),  # 5
        (-2844.5642, 1.0, 1.75512),
        (12.4171, 3.37, None),
        (-107.9407, 0.85, 1.755),
        (13.3392, 0.1, None),
        (14.0212, 3.94, 1.8081),  # 10
        (-50.6762, 0.45, None),
        (-33.9035, 0.85, 1.72916),
        (35.8201, d13, None),
        (0.0, 0.5, None),
        (19.296, 2.36, 1.603),  # 15
        (-26.934, 0.26, None),
        (47.5216, 3.01, 1.497),
        (-14.0374, 0.8, 1.883),
        (93.0171, 1.47, None),
        (-11.0274, 1.01, 1.8061),  # 20
        (-14.6834, d21, None),
        (17.5931, 3.02, 1.60602),
        (-25.5773, 0.5, None),
        (19.6188, 2.75, 1.603),
        (-29.8865, 0.8, 1.7725),  # 25
        (12.4803, 12.1, None),
        (77.2765, 2.53, 1.497),
        (-30.0964, 0.97, None),
        (-17.4141, 0.8, 1.84666),
        (-18.9266, d30, None),  # 30
        (0.0, 1.0, 1.5168),
        (0.0, 1.5, None),
        (0.0, 1.87, 1.5168),
        (0.0, 0.4, None),
        (0.0, 0.7, 1.5168),  # 35
        (0.0, d36, None),  # 36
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
print(json.dumps(out))
