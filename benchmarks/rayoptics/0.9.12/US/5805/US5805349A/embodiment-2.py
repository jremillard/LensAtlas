"""Retrofocus wide-angle lens, 12 elements, 1 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.05  # no value depends on it

POSITIONS = {  # object distance, d9, d14, d22
    1: (1e10, 1.01422, 0.24836, 2.31267),
    2: (38.9426, 1.00049, 0.23462, 2.340378),
    3: (10.564, 0.96666, 0.2008, 2.410824),
    4: (3.1013, 0.87825, 0.11239, 2.610354),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.5549, 0.0043132, 0.022542, -0.039521, 0.035445),
}  # fmt: skip


def rows(d9, d14, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (2.9737, 0.1269, 1.840421),  # 1
        (0.8305, 0.8209, None),
        (-13.6526, 0.1343, 1.772789),
        (3.0658, 0.209, None),
        (30.6872, 0.1194, 1.796681),  # 5
        (1.4953, 0.3358, 1.5168),
        (5.272, 0.0075, None),
        (2.4823, 0.3731, 1.79504),
        (-3.303, d9, None),
        (-5.3075, 0.1642, 1.48749),  # 10
        (-1.7553, 0.0075, None),
        (1.4454, 0.3731, 1.48749),
        (-1.1881, 0.1493, 1.796681),
        (5.9495, d14, None),
        (0.0, 0.0746, None),  # 15
        (4.4468, 0.4478, 1.840421),
        (2.2993, 0.0597, None),
        (6.8178, 0.209, 1.51823),
        (-1.4444, 0.0075, None),
        (4.4145, 0.0746, 1.80384),  # 20
        (1.1016, 0.403, 1.48749),
        (-2.464, d22, None),  # 22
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
