"""Zoom lens, 11 elements, 5.15 to 14.68 mm, f/1.2 to 2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.26  # no value depends on it

POSITIONS = {  # d3, d9, d18, d20
    1: (0.861, 15.237, 4.731, 1.886),
    2: (5.083, 5.748, 7.043, 2.645),
    3: (11.023, 0.7, 11.271, 2.517),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-1.0, -4.0378e-05, 8.607e-07, -8.74924e-09, 3.09381e-11),
    5: (-0.331132, -7.537e-05, 5.36579e-07, 1.17898e-08, 0.0),
    8: (-0.34953, -5.47999e-05, -7.47755e-07, 0.0, 0.0),
    9: (-5.098141, -3.99757e-05, -9.57936e-07, -2.10224e-09, 0.0),
    10: (-0.272212, -8.04629e-05, 5.21057e-07, -4.57614e-09, 0.0),
    11: (-29.881718, 0.000112015, -6.87962e-08, -9.30535e-09, 8.36742e-11),
    16: (0.361971, -0.000243152, -8.73983e-06, -1.03646e-08, 0.0),
    19: (1.332029, 0.000173582, -3.21943e-06, 0.0, 0.0),
    20: (-1.0, 0.000351212, -6.15455e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d18, d20):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (46.179, 0.7, 2.00272),  # 1
        (28.942, 3.585, 1.91082),
        (500.0, d3, None),
        (240.007, 0.7, 1.85066),
        (7.594, 4.501, None),  # 5
        (-21.19, 0.5, 1.48749),
        (300.0, 0.567, None),
        (19.56, 1.732, 2.09884),
        (40.71, d9, None),
        (9.375, 2.774, 1.8047),  # 10
        (-49.53, 0.1, None),
        (12.719, 2.202, 1.8042),
        (-30.702, 0.35, 1.76182),
        (5.799, 1.5, None),
        (0.0, 0.893, None),  # 15
        (-16.832, 0.5, 1.68893),
        (6.645, 3.014, 1.7725),
        (-10.845, d18, None),
        (11.663, 1.742, 1.85135),
        (21.819, d20, None),  # 20
        (0.0, 0.3, 1.5168),
        (0.0, 0.3, None),
        (0.0, 0.5, 1.5168),
        (0.0, 0.6, None),  # 24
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
