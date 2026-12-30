"""Zoom lens, 5 elements, 29 to 96.5 mm, f/6 to 8.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.1  # nm
STOP = 4
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8, d10
    1: (2.8, 13.231, 6.217),
    2: (12.789, 4.098, 36.503),
    3: (16.328, 1.861, 54.7211),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    1: (0.0, 2.3075e-06, 1.2933e-07, -2.1329e-09, 2.1798e-11, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, 4.5598e-05, -4.446e-07, 1.2017e-08, -1.5272e-10, 0.0, 0.0, 0.0, 0.0),
    8: (0.0, 8.0663e-05, 1.0308e-06, -6.5724e-09, 9.2429e-11, 0.0, 0.0, 0.0, 0.0),
    9: (-1.54974, 0.0, 3.522e-07, -3.6546e-09, -4.1734e-11, 1.3967e-12, -1.7409e-14, 7.9515e-17, -3.6689e-21),
}  # fmt: skip


def rows(d4, d8, d10):
    """Surfaces 1 to 10: radius (0 is flat), thickness, index."""
    return [
        (14.41, 3.8, 1.623),  # 1
        (-29.856, 1.03, 1.748),
        (25.5482, 2.0, None),
        (0.0, d4, None),
        (-9.006, 1.362, 1.748),  # 5
        (-14.182, 0.2, None),
        (65.773, 4.37, 1.591),
        (-10.764, d8, None),
        (-12.148, 1.242, 1.554),
        (250.0, d10, None),  # 10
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
