"""Projection lens for flat display panels, wide angle. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.49  # no value depends on it

POSITIONS = {  # object distance, d8, d17, d21
    1: (544.12, 11.286, 3.382, 0.43984),
    2: (648.34, 11.313, 3.355, 0.44021),
    3: (778.71, 11.336, 3.332, 0.4401),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (4.024, 5.403579e-06, -7.515931e-09, 4.387823e-12, 3.086128e-15, -4.918884e-18, 1.752408e-21),
    2: (-0.53171, 3.328325e-06, 1.202511e-08, -8.461645e-11, 7.278228e-14, 2.596786e-16, -4.23094e-19),
}  # fmt: skip


def rows(d8, d17, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (103.1989, 4.5, 1.491738),  # 1
        (18.84932, 23.63, None),
        (-60.368, 2.2, 1.744),
        (36.41, 14.89, None),
        (118.802, 8.41, 1.74949),  # 5
        (-57.29, 20.02, None),
        (0.0, 38.56, None),
        (0.0, d8, None),
        (54.12, 6.97, 1.496998),
        (-24.896, 2.97, 1.7725),  # 10
        (-47.77, 17.99, None),
        (55.935, 1.98, 1.84666),
        (28.708, 1.87, None),
        (32.324, 5.92, 1.496998),
        (-93.672, 0.94, None),  # 15
        (37.005, 4.69, 1.48749),
        (-599.472, d17, None),
        (0.0, 24.0, 1.516328),
        (0.0, 4.0, None),
        (0.0, 3.0, 1.48749),  # 20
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
lens = build(table, distance=distance)
out["image_1"] = focus(lens)
out["magnification_1"] = magnification(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
out["magnification_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=distance)
out["image_3"] = focus(lens)
out["magnification_3"] = magnification(lens)
print(json.dumps(out))
