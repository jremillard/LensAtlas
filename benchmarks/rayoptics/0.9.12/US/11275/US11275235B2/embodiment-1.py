"""Zoom lens, 23 elements, 18.51 to 55 mm, f/2.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 26
EPD = 0.93  # no value depends on it

POSITIONS = {  # d15, d22, d25
    1: (1.0, 40.64, 27.91),
    2: (37.03, 6.22, 26.29),
    3: (56.44, 8.35, 4.76),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 1.17132e-07, 2.00609e-10, -6.3426e-14, -8.77421e-16, 1.07022e-18, -4.07739e-22),
    8: (0.0, 2.33637e-07, -3.5092e-10, 4.91678e-13, -1.87914e-15, 2.11185e-18, -7.95735e-22),
    16: (0.0, 1.52337e-06, 3.92617e-10, -6.6693e-12, 4.08911e-14, -1.32108e-16, 1.39906e-19),
    27: (0.0, -1.85005e-06, -5.64411e-10, -7.60025e-13, 3.22096e-16, -2.9384e-19, 0.0),
}  # fmt: skip


def rows(d15, d22, d25):
    """Surfaces 1 to 41: radius (0 is flat), thickness, index."""
    return [
        (80.135, 3.0, 2.02204),  # 1
        (32.951, 18.11, None),
        (-62.066, 2.0, 1.88067),
        (-1776.801, 0.08, None),
        (72.872, 5.42, 1.7352),  # 5
        (218.615, 2.0, None),
        (234.279, 7.96, 1.43875),
        (-92.825, 5.47, None),
        (259.085, 1.47, 1.81474),
        (44.508, 10.5, 1.4565),  # 10
        (523.657, 0.5, None),
        (100.09, 10.01, 1.6976),
        (-97.082, 0.5, None),
        (164.242, 4.08, 1.9225),
        (-794.404, d15, None),  # 15
        (43.076, 0.92, 1.6968),
        (22.929, 11.23, None),
        (-36.942, 0.7, 1.43425),
        (64.056, 1.53, None),
        (66.757, 0.7, 1.89286),  # 20
        (25.949, 6.67, 2.00069),
        (374.128, d22, None),
        (-44.872, 0.7, 2.00069),
        (387.544, 5.39, 1.89286),
        (-54.171, d25, None),  # 25
        (0.0, 1.01, None),
        (35.353, 7.84, 1.881),
        (-5320.728, 0.5, None),
        (50.09, 7.18, 1.43385),
        (-68.081, 1.27, 1.741),  # 30
        (32.944, 0.5, None),
        (28.607, 7.85, 1.43385),
        (-267.543, 0.5, None),
        (31.451, 0.73, 2.00069),
        (16.923, 8.94, 1.43385),  # 35
        (1099.041, 21.07, None),
        (-23.865, 1.33, 1.9525),
        (25.045, 6.36, 1.9225),
        (-71.281, 0.5, None),
        (54.202, 3.0, 1.98612),  # 40
        (25737.383, 12.95, None),  # 41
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
