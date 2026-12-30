"""Zoom lens, 10 elements, 20.61 to 83 mm, f/3.65 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d14, d17, d19, d23
    1: (51.55, 1.38, 4.31, 6.6, 9.102201),
    2: (19.68, 0.66, 5.04, 2.18, 34.707998),
    3: (0.89, 0.5, 5.03, 0.85, 70.011482),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 5.57735e-06, -4.2314e-08, 9.37701e-11, -1.93623e-14, -8.37621e-17),
    4: (0.0, 1.46115e-06, -4.39763e-08, 8.12741e-11, 2.5353e-14, -1.70992e-16),
    12: (0.0, -7.8603e-05, 2.75306e-07, 4.71828e-09, -3.73239e-11, 8.2157e-14),
    13: (0.0, -4.18004e-05, 3.35351e-07, 3.77339e-09, -3.11773e-11, 7.09781e-14),
    20: (0.0, 3.10668e-05, 1.27895e-07, -1.2956e-09, 1.02484e-11, -1.875e-14),
    21: (0.0, 2.54527e-05, 1.27013e-07, -1.31732e-09, 9.9619e-12, -7.65908e-15),
}  # fmt: skip


def rows(d6, d14, d17, d19, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (78.919, 1.76, 1.59349),  # 1
        (22.313, 20.21, None),
        (-91.148, 2.0, 1.52996),
        (211.982, 0.15, None),
        (98.769, 3.06, 1.92286),  # 5
        (523.221, d6, None),
        (0.0, 1.11, None),
        (30.236, 2.44, 1.43875),
        (94.436, 6.77, None),
        (17.405, 7.25, 1.43875),  # 10
        (-48.54, 0.15, None),
        (-72.393, 1.72, 1.6968),
        (-51.407, 0.5, None),
        (0.0, d14, None),
        (741.421, 0.7, 1.85025),  # 15
        (19.63, 5.88, None),
        (0.0, d17, None),
        (78.348, 5.13, 1.5927),
        (-27.791, d19, None),
        (80.319, 2.5, 1.52996),  # 20
        (61.429, 9.22, None),
        (-21.575, 1.3, 1.8061),
        (-58.018, d23, None),  # 23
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
