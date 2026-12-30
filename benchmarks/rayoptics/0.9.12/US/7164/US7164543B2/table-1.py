"""Zoom lens, 10 elements, 5.943 to 16.81 mm, f/2.73 to 4.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.3  # no value depends on it

POSITIONS = {  # d7, d14, d18, d26
    1: (13.42365, 0.79704, 3.55551, 0.763425),
    2: (6.01622, 7.29315, 4.46682, 0.76365),
    3: (0.99712, 0.93803, 15.84105, 0.764493),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (14.8396, 5.9983e-05, 5.6078e-06, -2.6503e-07, 1.8373e-08),
    9: (-0.9099, 8.4696e-05, 2.0547e-06, -4.2671e-08, 0.0),
}  # fmt: skip


def rows(d7, d14, d18, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (18.0602, 0.8, 1.882997),  # 1
        (5.9822, 1.6, None),
        (0.0, 7.5, 1.882997),
        (0.0, 0.3, None),
        (-25.6568, 0.8, 1.882997),  # 5
        (19.5373, 1.6, 1.79491),
        (-20.4288, d7, None),
        (0.0, 0.2, None),
        (6.4817, 2.0, 1.589129),
        (-3792.6024, 0.7, None),  # 10
        (12.0466, 1.0, 1.84666),
        (5.733, 0.8, None),
        (29.9788, 1.3, 1.696797),
        (-36.023, d14, None),
        (11.0078, 1.3, 1.496999),  # 15
        (25.5827, 0.2, None),
        (9.6134, 2.4, 1.84666),
        (6.65, d18, None),
        (11.1556, 1.0, 1.882997),
        (7.6371, 2.0, None),  # 20
        (16.1406, 1.6, 1.696797),
        (-25.8938, 0.5, None),
        (0.0, 1.66, 1.51633),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),  # 25
        (0.0, d26, None),  # 26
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
