"""Zoom lens, 8 elements, 4.39 to 13.28 mm, f/2.78 to 4.37. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.22  # no value depends on it

POSITIONS = {  # object distance, d6, d14, d16
    1: (1e10, 13.24697, 2.7793, 3.4499),
    2: (1e10, 5.96984, 2.08223, 7.46635),
    3: (1e10, 1.4, 3.25837, 14.81779),
    4: (100.0, 13.24697, 2.51945, 3.70974),
    5: (100.0, 5.96984, 1.5, 8.04858),
    6: (100.0, 1.4, 1.5, 16.57617),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -5.6589e-05, -3.9492e-05, 6.8699e-07),
    5: (0.0, 0.0013917, -7.557e-05, 7.7507e-06),
    8: (0.0, -8.7478e-05, 1.2731e-05, 9.8692e-07),
    14: (0.0, 0.0031309, 0.00010134, 1.5628e-05),
}  # fmt: skip


def rows(d6, d14, d16):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (8.3849, 1.7982, 1.58423),  # 1
        (9.8428, 0.6, None),
        (28.054, 1.0, 1.72916),
        (3.5362, 3.0222, None),
        (12.8838, 1.2, 1.58423),  # 5
        (18.5909, d6, None),
        (0.0, 1.0, None),
        (26.1792, 1.2, 1.5254),
        (51.3543, 0.1, None),
        (4.618, 3.55, 1.58913),  # 10
        (-7.4, 1.0, 1.834),
        (25.0466, 0.6, None),
        (-16.5805, 1.0589, 1.5254),
        (-24.7585, d14, None),
        (7.9289, 1.8, 1.48749),  # 15
        (39.2941, d16, None),
        (0.0, 1.9, 1.54771),
        (0.0, 0.8, None),
        (0.0, 0.75, 1.51633),
        (0.0, 1.15, None),  # 20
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["image_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
out["image_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
out["image_3"] = focus(lens)
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_4"] = focus(lens)
distance, *spaces = POSITIONS[5]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_5"] = focus(lens)
distance, *spaces = POSITIONS[6]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_6"] = focus(lens)
print(json.dumps(out))
