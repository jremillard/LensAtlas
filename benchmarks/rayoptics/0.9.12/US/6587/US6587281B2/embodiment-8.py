"""Zoom lens, 11 elements, 5.921 to 58.019 mm, f/2.82 to 3.54. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.3  # no value depends on it

POSITIONS = {  # d5, d10, d11, d16, d18, d20
    1: (0.87, 23.14, 5.03, 3.5, 4.95, 2.0),
    2: (12.13, 11.89, 1.09, 5.15, 7.23, 2.0),
    3: (21.81, 2.21, 0.75, 10.31, 2.42, 2.0),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (-1.594, 4.77645e-05, 1.03633e-06, -4.33729e-08),
    17: (0.0, -0.000185332, 1.6869e-06, 0.0),
    18: (43.051, -2.58445e-05, 1.24478e-06, 1.79724e-07),
}  # fmt: skip


def rows(d5, d10, d11, d16, d18, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (51.231, 1.8, 1.84666),  # 1
        (28.759, 6.7, 1.497),
        (-360.75, 0.1, None),
        (25.924, 4.1, 1.72),
        (90.885, d5, None),  # 5
        (97.158, 1.1, 1.834),
        (8.088, 4.3, None),
        (-29.79, 0.85, 1.51823),
        (9.679, 3.2, 1.84666),
        (35.803, d10, None),  # 10
        (0.0, d11, None),
        (13.254, 2.0, 1.8061),
        (-671.816, 1.0, None),
        (5.407, 2.4, 1.51633),
        (42.766, 0.8, 1.80518),  # 15
        (4.504, d16, None),
        (10.659, 2.7, 1.58913),
        (-35.937, d18, None),
        (0.0, 3.03, 1.51633),
        (0.0, d20, None),  # 20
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
