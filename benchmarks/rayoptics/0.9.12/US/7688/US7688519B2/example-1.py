"""Zoom lens, 12 elements, 5.96 to 56.31 mm, f/2.88 to 4.33. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.3  # no value depends on it

POSITIONS = {  # d5, d13, d16, d22, d26, d28
    1: (1.09, 10.9, 3.96, 7.76, 6.49, 0.495523),
    2: (8.5, 4.12, 1.52, 13.33, 10.13, 0.495853),
    3: (17.76, 1.6, 0.65, 22.82, 4.03, 0.502316),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (15.1736, 0.000185461, -9.02884e-07, -3.10691e-08, 1.1955e-09, -1.22545e-11),
    15: (4.53019, -3.09819e-05, 3.23536e-09, -1.36e-07, 2.22415e-09, 0.0),
    17: (-0.440287, -4.81219e-05, -2.43245e-06, 3.65244e-07, -1.28667e-08, 0.0),
}  # fmt: skip


def rows(d5, d13, d16, d22, d26, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (29.084, 1.3, 1.805181),  # 1
        (19.623, 4.4, 1.496999),
        (692.725, 0.15, None),
        (22.287, 2.65, 1.603112),
        (83.412, d5, None),  # 5
        (-44.328, 0.65, 1.882997),
        (7.975, 2.4, None),
        (0.0, 8.8, 2.0033),
        (0.0, 0.1, None),
        (108.169, 0.55, 1.772499),  # 10
        (9.326, 0.47, None),
        (9.564, 1.55, 1.92286),
        (20.893, d13, None),
        (0.0, 1.0, None),
        (23.802, 1.0, 1.772499),  # 15
        (44.427, d16, None),
        (7.635, 2.15, 1.693501),
        (59.45, 1.53, None),
        (17.036, 0.55, 1.84666),
        (6.502, 0.75, None),  # 20
        (25.637, 1.2, 1.603112),
        (-34.014, d22, None),
        (18.301, 2.7, 1.603112),
        (-16.384, 0.3, None),
        (-17.932, 0.55, 1.92286),  # 25
        (-32.789, d26, None),
        (0.0, 2.0, 1.51633),
        (0.0, d28, None),  # 28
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
