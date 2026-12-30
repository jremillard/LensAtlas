"""Retrofocus wide-angle lens, 12 elements, 1 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.05  # no value depends on it

POSITIONS = {  # object distance, d9, d14, d21
    1: (1e10, 0.74209, 0.14925, 2.30931),
    2: (39.5977, 0.71751, 0.13696, 2.345994),
    3: (9.6147, 0.64273, 0.09957, 2.458152),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.5237, -0.089363, 0.047092, -0.062202, -0.094576),
}  # fmt: skip


def rows(d9, d14, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (3.2706, 0.1269, 1.840421),  # 1
        (0.7073, 0.7463, None),
        (-4.9654, 0.1194, 1.804109),
        (1.0339, 0.4478, 1.5168),
        (-9.0659, 0.0384, None),  # 5
        (178.7856, 0.1343, 1.772789),
        (4.0967, 0.2228, None),
        (2.4144, 0.3358, 1.79504),
        (-4.1672, d9, None),
        (3.7092, 0.1642, 1.4645),  # 10
        (-2.1747, 0.0075, None),
        (1.6014, 0.3731, 1.4645),
        (-1.2749, 0.1493, 1.840421),
        (37.3311, d14, None),
        (0.0, 0.1119, None),  # 15
        (7.1753, 0.3731, 1.840421),
        (1.0679, 0.2985, 1.51823),
        (-1.5358, 0.0075, None),
        (-25.2282, 0.0746, 1.80384),
        (0.9805, 0.403, 1.48749),  # 20
        (-1.5409, d21, None),  # 21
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
