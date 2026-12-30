"""Zoom lens, 11 elements, 5.5 to 52.42 mm, f/2.88 to 4.33. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.27  # no value depends on it

POSITIONS = {  # d5, d13, d14, d20, d24, d26
    1: (1.37, 7.41, 9.08, 6.29, 5.5, 0.495486),
    2: (4.41, 1.08, 7.0, 12.82, 7.37, 0.498111),
    3: (18.2, 1.31, 0.52, 23.4, 3.05, 0.490969),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (13.7463, 0.00031682, -3.27593e-06, 1.36507e-08, 9.33347e-10, -1.60821e-11),
    15: (1.2461, -0.00028643, -1.26083e-06, -1.15832e-07, 1.34362e-09, 0.0),
}  # fmt: skip


def rows(d5, d13, d14, d20, d24, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (30.191, 1.3, 1.805181),  # 1
        (20.205, 4.1, 1.496999),
        (259.345, 0.15, None),
        (21.276, 2.75, 1.603112),
        (78.535, d5, None),  # 5
        (-38.339, 0.65, 1.882997),
        (6.774, 2.6, None),
        (0.0, 8.8, 2.0033),
        (0.0, 0.09, None),
        (-313577.572, 0.55, 1.696797),  # 10
        (17.444, 0.39, None),
        (15.058, 1.25, 1.92286),
        (49.91, d13, None),
        (0.0, d14, None),
        (10.461, 2.5, 1.693501),  # 15
        (-49.586, 3.12, None),
        (16.304, 0.55, 1.92286),
        (8.102, 1.15, None),
        (44.623, 1.2, 1.603112),
        (-43.22, d20, None),  # 20
        (14.688, 3.25, 1.603112),
        (-17.248, 0.3, None),
        (-16.503, 0.55, 1.92286),
        (-28.734, d24, None),
        (0.0, 2.0, 1.51633),  # 25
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
