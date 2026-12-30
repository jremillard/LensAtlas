"""Zoom lens, 12 elements, 8.8 to 49.98 mm, f/2 to 2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11  # not given in the patent
EPD = 0.44  # no value depends on it

POSITIONS = {  # d5, d10, d12, d17, d21
    1: (1.035, 17.5, 7.014, 9.2, 1.8),
    2: (11.36, 7.175, 6.209, 10.005, 1.795127),
    3: (15.81, 2.725, 12.229, 3.985, 1.798371),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (-1.30254, -5.2583e-05, 7.6184e-08, -5.39289e-09, 1.23222e-10),
    18: (3.82172, -4.80343e-05, 1.81638e-07, -7.15364e-09, 4.83428e-11),
}  # fmt: skip


def rows(d5, d10, d12, d17, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (61.672, 0.9, 1.80518),  # 1
        (23.949, 4.3, 1.51633),
        (-67.117, 0.2, None),
        (17.947, 3.1, 1.62299),
        (60.033, d5, None),  # 5
        (29.558, 0.7, 1.72),
        (7.85, 2.8, None),
        (-10.41, 0.7, 1.6968),
        (12.386, 1.8, 1.84666),
        (-98.185, d10, None),  # 10
        (21.07, 1.8, 1.6968),
        (219.381, d12, None),
        (90.216, 1.7, 1.62299),
        (-33.26, 0.2, None),
        (36.082, 0.95, 1.84666),  # 15
        (11.158, 3.8, 1.6968),
        (-35.044, d17, None),
        (-50.0, 0.8, 1.583),
        (-46.872, 2.0, None),
        (0.0, 4.73, 1.51633),  # 20
        (0.0, d21, None),  # 21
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
