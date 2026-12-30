"""Zoom lens, 13 elements, 29 to 100.53 mm, f/3.45 to 4.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d9, d15, d22, d26
    1: (0.5, 2.06, 14.02, 10.23, 41.925356),
    2: (11.41, 3.46, 7.5, 8.37, 54.682162),
    3: (26.87, 5.33, 1.65, 7.18, 65.612746),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.40664e-06, -2.16669e-09, 6.2348e-12, 0.0),
    24: (0.0, 3.84723e-06, -3.92884e-08, 3.96369e-10, -4.61841e-12),
}  # fmt: skip


def rows(d5, d9, d15, d22, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (70.805, 1.7, 1.846659),  # 1
        (42.561, 7.99, 1.696797),
        (170.878, 0.1, None),
        (56.638, 4.92, 1.696797),
        (179.665, d5, None),  # 5
        (68.405, 1.5, 1.804),
        (16.581, 4.65, None),
        (1611.036, 1.55, 1.805181),
        (-120.905, d9, None),
        (-51.179, 1.0, 1.804),  # 10
        (25.714, 0.45, None),
        (23.01, 2.93, 1.805181),
        (-127.838, 0.73, None),
        (-35.068, 0.8, 1.772499),
        (174.407, d15, None),  # 15
        (0.0, 0.3, None),
        (211.934, 1.55, 1.603112),
        (-96.893, 0.22, None),
        (22.077, 4.88, 1.696797),
        (-37.091, 0.37, None),  # 20
        (-26.587, 3.94, 1.800999),
        (132.289, d22, None),
        (67.196, 5.9, 1.583126),
        (-19.777, 3.56, None),
        (-13.582, 1.29, 1.805181),  # 25
        (-20.431, d26, None),  # 26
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
