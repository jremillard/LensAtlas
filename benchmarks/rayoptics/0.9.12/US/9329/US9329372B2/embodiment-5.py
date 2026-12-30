"""Zoom lens, 16 elements, 18 to 72 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 21
EPD = 0.9  # no value depends on it

POSITIONS = {  # d8, d15, d20
    1: (38.04, 2.43, 40.3),
    2: (16.77, 35.62, 28.38),
    3: (7.02, 72.78, 0.98),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 1.19748e-06, -1.01092e-10, 2.64659e-14, 2.61525e-17, -4.38423e-21),
    14: (0.0, -2.04406e-06, 1.89826e-09, -4.25645e-12, 3.33347e-15, -1.72266e-18),
    15: (0.0, -1.30309e-06, 2.29967e-09, -4.87658e-12, 4.0705e-15, -1.88237e-18),
    16: (0.0, 4.51838e-06, 9.87511e-09, -1.68427e-10, 1.18905e-12, -3.25353e-15),
}  # fmt: skip


def rows(d8, d15, d20):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (122.98756, 3.0, 1.696797),  # 1
        (35.88815, 28.76364, None),
        (-983.76737, 2.0, 1.51633),
        (114.44384, 4.80848, None),
        (-140.00941, 2.0, 1.58913),  # 5
        (68.19706, 0.05717, None),
        (61.3597, 5.4845, 1.805181),
        (126.76209, d8, None),
        (133.52188, 9.39853, 1.496999),
        (-97.417, 0.17467, None),  # 10
        (74.19099, 13.22655, 1.43875),
        (-63.85836, 2.0, 1.85478),
        (-133.80088, 0.2, None),
        (218.51676, 6.75488, 1.583126),
        (-100.84106, d15, None),  # 15
        (-38.76564, 1.0, 1.583126),
        (64.33231, 2.5, None),
        (-42.23901, 1.0, 1.882997),
        (150.0536, 3.78925, 1.755199),
        (-36.86642, d20, None),  # 20
        (0.0, 1.97983, None),
        (56.18245, 5.18489, 1.48749),
        (-23.38333, 1.2, 1.548141),
        (-81.00659, 25.19314, None),
        (68.40261, 4.42842, 1.496999),  # 25
        (108773.0277, 6.75821, None),
        (195.13284, 5.1494, 1.496999),
        (-31.255, 2.11614, None),
        (-28.62267, 1.2, 1.90366),
        (-65.47272, 45.03, None),  # 30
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
