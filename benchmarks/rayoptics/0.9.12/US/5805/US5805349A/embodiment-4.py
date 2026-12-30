"""Retrofocus wide-angle lens, 9 elements, 1 mm, f/2.87. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.05  # no value depends on it

POSITIONS = {  # object distance, d6, d9, d16
    1: (1e10, 1.13372, 0.16119, 2.3133),
    2: (39.4722, 1.12045, 0.14792, 2.339838),
    3: (9.4891, 1.08026, 0.10773, 2.420204),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.6653, -0.081825, -0.019856, -0.0061216, -0.011427),
}  # fmt: skip


def rows(d6, d9, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (10.1795, 0.1269, 1.796681),  # 1
        (0.7688, 0.7463, None),
        (5.5736, 0.1343, 1.772789),
        (2.0069, 0.2353, None),
        (2.1049, 0.4104, 1.79504),  # 5
        (-6.5537, d6, None),
        (1.3145, 0.3511, 1.4645),
        (-1.0293, 0.1088, 1.796681),
        (-9.8784, d9, None),
        (0.0, 0.1, None),  # 10
        (7.4363, 0.3723, 1.796681),
        (1.2189, 0.2985, 1.51823),
        (-1.4851, 0.0075, None),
        (3.0371, 0.0746, 1.80384),
        (1.1072, 0.3298, 1.48749),  # 15
        (-2.4042, d16, None),  # 16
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
out["magnification_2"] = magnification(lens)
out["image_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
out["image_3"] = focus(lens)
print(json.dumps(out))
