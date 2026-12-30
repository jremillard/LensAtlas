"""Zoom lens, 9 elements, 6.62 to 44.45 mm, f/3.31 to 5.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.33  # no value depends on it

POSITIONS = {  # d4, d10, d16, d18
    1: (0.63, 14.36, 2.87, 5.46),
    2: (6.95, 8.68, 11.59, 4.07),
    3: (13.62, 1.67, 13.34, 3.17),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 3.55846e-05, -7.84781e-08, 3.91858e-10, -1.35153e-12),
    5: (0.0, 5.3052e-05, 3.44321e-06, -2.64614e-09, -4.17059e-10),
    6: (0.0, -0.000290084, 6.88077e-06, -1.25164e-07, 4.82695e-09),
    12: (0.0, -0.000766431, -1.2622e-05, -2.78834e-07, 1.49151e-07),
    13: (0.0, 0.000571686, -3.43827e-06, 8.72738e-07, 1.92117e-07),
    17: (0.0, 0.000370848, -6.6805e-06, -1.1801e-06, 3.67358e-08),
    18: (0.0, 0.000346958, -1.92683e-05, -9.42946e-07, 3.50981e-08),
}  # fmt: skip


def rows(d4, d10, d16, d18):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (164.29, 0.8, 1.92286),  # 1
        (42.006, 0.1, None),
        (20.528, 3.23, 1.6935),
        (-36.13, d4, None),
        (-17.43, 0.8, 1.83481),  # 5
        (9.847, 0.89, None),
        (14.81, 1.96, 1.92286),
        (-53.551, 0.45, None),
        (-19.236, 0.79, 1.883),
        (33.352, d10, None),  # 10
        (0.0, 0.14, None),
        (4.993, 2.2, 1.497),
        (-16.289, 0.1, None),
        (6.943, 1.95, 1.51633),
        (32.067, 0.69, 1.6668),  # 15
        (3.446, d16, None),
        (21.059, 1.95, 1.6935),
        (-32.749, d18, None),
        (0.0, 0.4, 1.54771),
        (0.0, 0.5, None),  # 20
        (0.0, 0.5, 1.51633),
        (0.0, 0.37, None),  # 22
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
# From surface 18, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[17:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 18, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[17:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 18, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[17:-1])
print(json.dumps(out))
