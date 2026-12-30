"""Zoom lens, 14 elements, 27.526 to 55 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d6, d9, d13, d18, d25
    1: (1e10, 44.131, 6.651, 5.452, 15.036, 38.55),
    2: (1e10, 18.925, 6.651, 13.733, 9.985, 45.415),
    3: (1e10, 10.834, 6.651, 17.606, 7.764, 51.402),
    4: (427.604, 48.087, 2.695, 5.452, 15.036, 38.54865),
    5: (443.078, 23.068, 2.509, 13.733, 9.985, 45.44342),
    6: (443.784, 15.22, 2.267, 17.606, 7.764, 51.45538),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-1.3101, -2.7453e-07, -1.1797e-10, -9.9315e-13, 5.9137e-16),
    18: (-5.7915, 0.0, 0.0, -4.4142e-11, 6.5813e-14),
}  # fmt: skip


def rows(d6, d9, d13, d18, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (78.335, 3.0, 1.603),  # 1
        (29.816, 11.5, None),
        (-672.667, 2.4, 1.603),
        (40.35, 0.1, None),
        (40.436, 4.2, 1.86074),  # 5
        (58.651, d6, None),
        (41.147, 1.6, 1.86074),
        (26.873, 7.5, 1.5186),
        (-272.748, d9, None),
        (137.583, 3.6, 1.603),  # 10
        (-127.621, 0.1, None),
        (39.423, 4.2, 1.62041),
        (92.872, d13, None),
        (-36.353, 2.6, 1.86074),
        (-25.024, 1.4, 1.49782),  # 15
        (1526.942, 1.8, None),
        (-493.881, 1.4, 1.51835),
        (52.468, d18, None),
        (190.478, 1.4, 1.86074),
        (44.48, 6.0, 1.49782),  # 20
        (-43.612, 0.1, None),
        (61.373, 3.8, 1.6968),
        (-143.833, 6.0, None),
        (-29.577, 2.0, 1.80454),
        (-38.903, d25, None),  # 25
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
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_4"] = magnification(lens)
distance, *spaces = POSITIONS[5]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_5"] = magnification(lens)
distance, *spaces = POSITIONS[6]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_6"] = magnification(lens)
print(json.dumps(out))
