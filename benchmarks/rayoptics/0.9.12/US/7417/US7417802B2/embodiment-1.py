"""Zoom lens, 21 elements, 1 to 5.84 mm, f/1.66 to 2.66. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 23
EPD = 0.05  # no value depends on it

POSITIONS = {  # d14, d22, d29, d34, d40
    1: (0.29, 8.3, 1.82, 1.15, 0.153972),
    2: (6.37, 2.22, 1.32, 1.65, 0.158917),
    3: (7.53, 1.06, 1.83, 1.14, 0.158739),
}

ASPHERES = {  # surface: K, A4, A6, A8
    19: (0.957065, -0.00180926, -4.75705e-05, 0.0),
    26: (-21.5005, 0.000586862, 2.13598e-05, -7.76637e-07),
}  # fmt: skip


def rows(d14, d22, d29, d34, d40):
    """Surfaces 1 to 40: radius (0 is flat), thickness, index."""
    return [
        (55.728, 0.94, 1.712995),  # 1
        (8.844, 4.12, None),
        (-834.144, 0.76, 1.719995),
        (20.789, 1.52, None),
        (75.948, 1.75, 1.84666),  # 5
        (-26.57, 3.79, None),
        (18.49, 2.89, 1.603112),
        (-18.49, 0.66, None),
        (-248.62, 0.58, 1.84666),
        (10.085, 0.36, None),  # 10
        (13.077, 1.78, 1.48749),
        (-45.518, 0.06, None),
        (9.697, 1.55, 1.719995),
        (405.903, d14, None),
        (11.623, 0.29, 1.882997),  # 15
        (2.651, 0.99, None),
        (-22.93, 1.2, 1.808095),
        (-3.673, 0.5, 1.8596),
        (6.115, 0.5, None),
        (5.964, 1.13, 1.60342),  # 20
        (-5.964, 0.2, 1.882997),
        (-10.871, d22, None),
        (0.0, 1.4, None),
        (-5.867, 0.23, 1.638539),
        (4.07, 1.14, 1.68329),  # 25
        (-18.373, 1.86, None),
        (30.383, 1.61, 1.548141),
        (-4.309, 0.29, 2.0033),
        (-7.062, d29, None),
        (137.286, 0.73, 1.622992),  # 30
        (-11.175, 0.06, None),
        (11.578, 0.29, 1.84666),
        (5.964, 1.49, 1.48749),
        (-12.755, d34, None),
        (11.547, 0.85, 1.48749),  # 35
        (-8.906, 0.26, 1.647689),
        (-114.307, 1.75, None),
        (0.0, 5.85, 1.58913),
        (0.0, 1.1, 1.51633),
        (0.0, d40, None),  # 40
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
