"""Retrofocus wide-angle lens, 12 elements, 1 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.05  # no value depends on it

POSITIONS = {  # object distance, d9, d21
    1: (1e10, 0.79702, 2.31321),
    2: (39.1645, 0.7669, 2.343502),
    3: (10.8576, 0.69217, 2.421191),
    4: (3.3949, 0.48909, 2.648358),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.5348, -0.022391, 0.010792, 0.007081, -0.04552),
}  # fmt: skip


def rows(d9, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (3.076, 0.1269, 1.796681),  # 1
        (0.7254, 0.7463, None),
        (24.8524, 0.1343, 1.772789),
        (2.617, 0.2239, None),
        (-12.5136, 0.1194, 1.804109),  # 5
        (1.3827, 0.3731, 1.5168),
        (94.947, 0.0075, None),
        (2.1886, 0.3358, 1.79504),
        (-4.1489, d9, None),
        (18.3774, 0.1642, 1.4645),  # 10
        (-2.5065, 0.0075, None),
        (1.3969, 0.3731, 1.4645),
        (-1.2591, 0.1493, 1.796681),
        (5.1811, 0.1493, None),
        (0.0, 0.1119, None),  # 15
        (5.2047, 0.3731, 1.796681),
        (1.4335, 0.2985, 1.51823),
        (-1.6205, 0.0075, None),
        (4.0487, 0.0746, 1.80384),
        (0.9718, 0.403, 1.48749),  # 20
        (-2.3739, d21, None),  # 21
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
out["image_3"] = focus(lens)
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_4"] = focus(lens)
print(json.dumps(out))
