"""Retrofocus wide-angle lens, 12 elements, 1 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.05  # no value depends on it

POSITIONS = {  # object distance, d9, d14, d21
    1: (1e10, 0.7734, 0.21478, 2.32808),
    2: (39.0239, 0.757, 0.2033, 2.356262),
    3: (10.7332, 0.71697, 0.17528, 2.427175),
    4: (3.2224, 0.61171, 0.1016, 2.629478),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.5074, -0.017896, -0.055703, 0.066113, -0.056751),
}  # fmt: skip


def rows(d9, d14, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (3.4449, 0.1277, 1.796681),  # 1
        (0.7977, 0.8262, None),
        (-12.8834, 0.1352, 1.796681),
        (2.0286, 0.1803, None),
        (8.2106, 0.1202, 1.79631),  # 5
        (1.7841, 0.338, 1.5168),
        (14.9093, 0.03, None),
        (2.9398, 0.3755, 1.804581),
        (-3.3167, d9, None),
        (-8.1707, 0.1652, 1.48749),  # 10
        (-1.7803, 0.0075, None),
        (1.4924, 0.338, 1.48749),
        (-1.2891, 0.338, 1.840421),
        (5.9201, d14, None),
        (0.0, 0.0751, None),  # 15
        (5.0476, 0.3755, 1.796681),
        (1.3988, 0.3004, 1.51823),
        (-1.4377, 0.0075, None),
        (4.5811, 0.0976, 1.834),
        (0.9899, 0.3004, 1.48749),  # 20
        (-2.4444, d21, None),  # 21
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
