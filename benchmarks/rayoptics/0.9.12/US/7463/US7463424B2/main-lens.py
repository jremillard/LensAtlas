"""Zoom lens, 16 elements, 1 to 19.8, f/1.7 to f/2.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.05  # no value depends on it

POSITIONS = {  # d7, d14, d23, d28
    1: (0.17, 9.85, 2.15, 0.87),
    2: (7.37, 2.65, 1.33, 1.7),
    3: (9.4, 0.62, 2.62, 0.41),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    19: (-1.32942, 5.70542e-05, 8.35356e-05, -1.07854e-05, 1.02316e-06, 1.11138e-07),
}  # fmt: skip


def rows(d7, d14, d23, d28):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (145.029, 0.59, 1.8061),  # 1
        (13.2, 2.25, 1.496999),
        (-39.556, 0.06, None),
        (14.399, 1.42, 1.43387),
        (-269.717, 0.04, None),  # 5
        (9.579, 1.03, 1.712995),
        (26.014, d7, None),
        (16.471, 0.23, 1.882997),
        (2.062, 1.08, None),
        (-6.377, 0.2, 1.834807),  # 10
        (9.296, 0.04, None),
        (4.687, 0.58, 1.92286),
        (-45.267, 0.18, 1.882997),
        (45.267, d14, None),
        (0.0, 1.55, None),  # 15
        (-5.755, 0.17, 1.834807),
        (8.801, 0.55, 1.805181),
        (-8.801, 0.11, None),
        (4.03, 0.97, 1.583126),
        (-6.54, 0.18, 1.762001),  # 20
        (6.54, 0.24, None),
        (73.76, 0.46, 1.622992),
        (-6.726, d23, None),
        (12.643, 0.45, 1.696797),
        (-12.643, 0.04, None),  # 25
        (5.586, 0.18, 1.84666),
        (2.529, 0.96, 1.696797),
        (26.884, d28, None),
        (0.0, 4.32, 1.58913),
        (0.0, 0.81, 1.51633),  # 30
        (0.0, 0.4088896, None),  # 31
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
