"""Telephoto lens, 10 elements, 105.025 mm, f/1.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d8, d20
    1: (1e10, 17.5667, 36.40494),
    2: (3148.0464, 13.91567, 40.05597),
    3: (857.3496, 4.28661, 49.68503),
}

ASPHERES = {  # surface: K, A4, A6
    8: (-0.19, 4.80154e-07, 5.46322e-11),
}  # fmt: skip


def rows(d8, d20):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (65.1262, 10.0, 1.618),  # 1
        (125.8931, 0.1, None),
        (66.3693, 12.0, 1.433852),
        (519.0687, 0.1, None),
        (55.6397, 7.0, 1.433852),  # 5
        (64.6481, 6.2, None),
        (10767.5395, 3.0, 1.57501),
        (39.8759, d8, None),
        (50.7155, 5.0, 1.49782),
        (150.0671, 5.8796, None),  # 10
        (0.0, 2.0, None),
        (39.7132, 6.0, 1.755),
        (153.9829, 3.8107, None),
        (-202.5206, 1.4, 1.60342),
        (26.1649, 5.4, None),  # 15
        (-508.7617, 5.0, 1.49782),
        (-44.2478, 4.0, None),
        (-28.0474, 1.6, 1.58144),
        (52.2303, 7.5, 1.883),
        (-41.8041, d20, None),  # 20
        (0.0, 2.0, 1.5168),
        (0.0, 0.68846, None),  # 22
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
# From surface 20, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[19:-1])
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
out["magnification_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_3"] = focus(lens)
out["magnification_3"] = magnification(lens)
print(json.dumps(out))
