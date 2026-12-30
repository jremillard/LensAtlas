"""Zoom lens, 11 elements, 38.9 to 197.989 mm, f/4.81 to 15.35. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d5, d7, d10, d13, d15, d21
    1: (1.27, 2.0, 0.9, 2.26608, 0.22344, 10.29365, 7.143364),
    2: (2.3918, 1.63, 2.82481, 0.93066, 0.18592, 7.90848, 27.102206),
    3: (0.77, 19.04448, 0.88, 12.52134, 0.29355, 0.55, 52.826172),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -4.9968e-05, -3.0993e-07, 6.5332e-09, -6.2392e-11),
    5: (0.0, -5.3087e-05, -2.4946e-07, 5.0351e-09, -4.8011e-11),
    6: (0.0, -2.0608e-05, -5.5658e-07, 1.098e-08, -1.4641e-10),
    9: (0.0, -2.7634e-05, 6.0064e-08, 8.913e-09, -2.0494e-10),
    13: (0.0, 8.3664e-05, 2.9972e-06, -3.5771e-08, 2.0351e-09),
    15: (0.0, -1.3598e-05, -1.8198e-06, 1.279e-08, -4.6464e-10),
    16: (0.0, 0.00025559, 8.428e-07, -2.2033e-08, 2.2846e-10),
    19: (0.0, 2.6201e-06, 7.3539e-07, -1.8396e-08, 8.7036e-11),
    20: (0.0, -4.9362e-05, 2.2412e-07, -6.3289e-09, -8.7032e-12),
}  # fmt: skip


def rows(d2, d5, d7, d10, d13, d15, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (16.7102, 1.05, 1.58144),  # 1
        (23.2731, d2, None),
        (-245.7686, 2.05, 1.497),
        (-11.3525, 0.5, 1.801),
        (-24.9633, d5, None),  # 5
        (-17.1245, 0.9, 1.7725),
        (-90.7512, d7, None),
        (0.0, 0.6, None),
        (42.481, 1.45, 1.69895),
        (-20.6455, d10, None),  # 10
        (-24.6802, 0.65, 1.788),
        (10.6701, 2.25, 1.497),
        (-20.8102, d13, None),
        (33.2817, 4.1, 1.497),
        (-11.316, d15, None),  # 15
        (-11.1044, 0.73, 1.7725),
        (72.1298, 0.05, None),
        (94.5956, 3.45, 1.72151),
        (-22.0046, 3.77, None),
        (-11.1347, 0.55, 1.788),  # 20
        (-34.0, d21, None),  # 21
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
