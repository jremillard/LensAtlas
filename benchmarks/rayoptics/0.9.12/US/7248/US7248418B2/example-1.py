"""Zoom lens, 9 elements, 5.82 to 15.5 mm, f/2.34 to 5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.29  # no value depends on it

POSITIONS = {  # d4, d7, d15, d19, d21
    1: (2.51, 7.3, 2.68, 1.0, 0.603878),
    2: (0.73, 5.16, 0.97, 6.62, 0.619422),
    3: (1.19, 0.8, 0.49, 11.01, 0.622644),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (-23.9711, -0.00263697, -0.000310017, -2.70261e-06, -6.08507e-06),
    15: (0.375824, 0.000345097, -0.000178596, 1.09833e-05, -4.36814e-06),
    16: (-4707610.0, 0.00647376, -0.000244585, 0.000135856, -1.02447e-05),
    17: (-3933610.0, 0.00570058, 0.000284537, -2.77559e-05, 2.99998e-05),
}  # fmt: skip


def rows(d4, d7, d15, d19, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (17.42, 0.8, 1.696797),  # 1
        (9.165, 2.5, None),
        (0.0, 6.5, 1.696797),
        (0.0, d4, None),
        (-13.555, 0.7, 1.696797),  # 5
        (50.746, 1.3, 1.834),
        (-22.278, d7, None),
        (0.0, 0.7, None),
        (5.953, 1.7, 1.733997),
        (20.439, 0.25, None),  # 10
        (-13.273, 1.7, 1.719995),
        (-3.864, 0.6, 1.800999),
        (-38.096, 0.2, None),
        (13.106, 1.7, 1.48749),
        (-4.634, d15, None),  # 15
        (159.392, 1.5, 1.49171),
        (112.51, 0.6, None),
        (-3.771, 0.7, 1.729157),
        (-18.062, d19, None),
        (0.0, 0.6, 1.51633),  # 20
        (0.0, d21, None),  # 21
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
