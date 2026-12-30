"""Zoom lens, 13 elements, 15.5 to 27.3 mm, f/2.9 to 3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14  # not given in the patent
EPD = 0.77  # no value depends on it

POSITIONS = {  # d6, d11, d14, d23
    1: (24.149, 3.125, 8.122, 37.773),
    2: (6.722, 8.179, 3.068, 46.9625),
    3: (3.46, 10.087, 1.16, 50.432),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.49, -4.987e-07, 7.015e-09, -2.808e-11, 5.38e-14),
}  # fmt: skip


def rows(d6, d11, d14, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (44.913, 2.5, 1.78797),  # 1
        (15.754, 14.5, None),
        (-328.018, 2.0, 1.80218),
        (34.778, 4.5, None),
        (36.438, 5.0, 1.7495),  # 5
        (174.054, d6, None),
        (30.163, 1.2, 1.80384),
        (18.063, 5.2, 1.4645),
        (-62.648, 1.407, None),
        (53.843, 5.0, 1.72),  # 10
        (-2680.597, d11, None),
        (-43.632, 1.5, 1.713),
        (13.83, 3.0, 1.72825),
        (93.325, d14, None),
        (34.869, 4.5, 1.50137),  # 15
        (-61.169, 0.5, None),
        (226.288, 2.0, 1.79504),
        (31.935, 2.5, None),
        (-495.542, 3.0, 1.59319),
        (-39.358, 0.2, None),  # 20
        (122.675, 8.3, 1.603),
        (-17.202, 1.8, 1.86074),
        (-33.645, d23, None),  # 23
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
