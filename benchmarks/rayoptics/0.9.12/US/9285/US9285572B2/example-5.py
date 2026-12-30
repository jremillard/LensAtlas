"""Zoom lens, 17 elements, 1 to 22.11 mm, f/1.67 to 3.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.05  # no value depends on it

POSITIONS = {  # d7, d14, d25, d30
    1: (0.21, 9.73, 2.37, 0.47),
    2: (7.19, 2.75, 0.84, 2.0),
    3: (9.47, 0.47, 1.88, 0.96),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    29: (-1.0018454883, -7.9898975e-07, -0.0014525817, -0.00049321637, 0.00054605707, -0.00013514024, -3.7802685e-05, -0.00023686218, 0.00019468326, 2.8049223e-05, -1.915607e-05, -6.1061492e-05, 5.1877463e-05, -1.6139247e-05, 1.8717212e-06),
    30: (-3.8141835, 5.8556502e-08, -0.00072279272, -0.00018563796, 0.00011090776, -9.6438483e-06, -7.1315497e-05, 7.3475709e-05, -4.9461437e-05, 1.2304938e-05, 1.2749181e-05, -1.5739952e-05, 7.999995e-06, -2.0762595e-06, 2.2460564e-07),
}  # fmt: skip


def rows(d7, d14, d25, d30):
    """Surfaces 1 to 33: radius (0 is flat), thickness, index."""
    return [
        (37.8997, 0.53, 1.80518),  # 1
        (12.2542, 2.26, 1.497),
        (-161.0099, 0.02, None),
        (21.837, 1.01, 1.497),
        (213.9649, 0.02, None),  # 5
        (9.8751, 1.25, 1.804),
        (29.3203, d7, None),
        (16.4363, 0.19, 1.883),
        (1.843, 1.03, None),
        (-6.9124, 0.17, 1.883),  # 10
        (7.9198, 0.02, None),
        (3.8093, 0.91, 1.84666),
        (-5.2712, 0.18, 1.83481),
        (18.1887, d14, None),
        (0.0, 1.18, None),  # 15
        (15.0718, 0.55, 1.744),
        (-8.9574, 0.07, None),
        (-7.1761, 0.19, 1.834),
        (4.319, 0.69, 1.76182),
        (-95.3957, 0.7, None),  # 20
        (7.7976, 0.53, 1.60311),
        (-71.7491, 0.02, None),
        (6.9894, 0.21, 1.83481),
        (3.5499, 0.64, 1.497),
        (11.1341, d25, None),  # 25
        (4.2762, 0.62, 1.51633),
        (15.3212, 0.22, 1.92286),
        (5.4361, 0.21, None),
        (5.49, 0.75, 1.56867),
        (-6.0266, d30, None),  # 30
        (0.0, 5.67, 1.51632),
        (0.0, 0.0, 1.51632),
        (0.0, 0.63, None),  # 33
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
