"""Zoom lens, 17 elements, 24.6 to 102 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d23, d26, d28, d30
    1: (2.44, 19.03, 0.8, 13.11, 1.0, 13.637295),
    2: (9.3, 5.67, 7.57, 6.34, 1.0, 31.346675),
    3: (41.41, 2.0, 9.2, 4.71, 12.58, 30.090771),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.93701e-05, 2.31122e-08, -1.67313e-10, 4.40103e-13),
    7: (0.0, -8.36603e-06, 1.58424e-07, -1.01097e-09, 7.4153e-12),
    8: (0.0, -9.92583e-06, 1.32318e-08, -2.07092e-10, 0.0),
    16: (0.0, -1.53495e-05, -2.84937e-08, 3.60916e-11, -4.0062e-13),
    17: (0.0, 1.35491e-05, -1.60301e-08, 2.06878e-11, 0.0),
    27: (0.0, -0.000159541, 7.20505e-07, -1.74745e-09, 8.7875e-14),
    28: (0.0, -0.000136842, 7.55431e-07, -2.16732e-09, 2.27327e-12),
}  # fmt: skip


def rows(d5, d14, d23, d26, d28, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (133.283, 2.4, 1.85478),  # 1
        (87.083, 6.17, 1.497),
        (550.059, 0.15, None),
        (50.802, 6.98, 1.59522),
        (146.905, d5, None),  # 5
        (0.0, 1.3, 1.7725),
        (15.549, 6.71, None),
        (-52.935, 1.0, 1.7725),
        (237.079, 2.65, 1.84666),
        (-42.98, 1.61, None),  # 10
        (-17.616, 1.0, 1.59522),
        (-134.606, 0.15, None),
        (72.524, 1.92, 1.90366),
        (-1276.143, d14, None),
        (0.0, 0.3, None),  # 15
        (18.428, 7.79, 1.58313),
        (-73.149, 2.42, None),
        (24.754, 1.2, 1.90366),
        (11.941, 7.84, 1.497),
        (-51.31, 0.15, None),  # 20
        (126.267, 4.45, 1.497),
        (-17.021, 1.0, 1.61772),
        (-211.188, d23, None),
        (144.617, 3.0, 1.84666),
        (-23.508, 0.9, 1.91082),  # 25
        (33.323, d26, None),
        (-80.32, 1.4, 1.854),
        (0.0, d28, None),
        (72.323, 5.97, 1.58267),
        (-66.523, d30, None),  # 30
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
