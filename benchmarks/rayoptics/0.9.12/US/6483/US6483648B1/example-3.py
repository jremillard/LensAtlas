"""Zoom lens, 12 elements, 14.36 to 140.5 mm, f/3.673 to 4.392. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.72  # no value depends on it

POSITIONS = {  # d5, d12, d15, d17, d22
    1: (1.2, 23.4, 1.634, 22.958, 34.751),
    2: (21.15, 8.306, 11.062, 15.281, 47.054),
    3: (33.259, 1.122, 38.777, 1.9, 45.988),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 2.065e-05, -3.5562e-09, 1.0752e-10, 0.0),
    8: (0.0, -2.7627e-05, -1.3305e-07, -2.4215e-10, 9.0912e-12),
    14: (0.0, -2.5925e-05, -4.5685e-08, 4.1569e-10, -3.7206e-12),
    21: (0.0, 7.8335e-06, -2.1504e-08, 1.1794e-10, -6.0983e-15),
    22: (0.0, 1.8613e-05, -2.3916e-08, 1.1243e-10, 0.0),
}  # fmt: skip


def rows(d5, d12, d15, d17, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (89.318, 1.5, 1.84666),  # 1
        (45.943, 8.6, 1.60311),
        (-421.79, 0.1, None),
        (38.485, 5.0, 1.497),
        (159.848, d5, None),  # 5
        (-1925.623, 0.85, 1.7725),
        (18.057, 5.976, None),
        (-27.494, 0.8, 1.762),
        (26.944, 0.222, None),
        (29.107, 5.678, 1.84666),  # 10
        (-14.567, 0.85, 1.801),
        (81.707, d12, None),
        (0.0, 0.85, None),
        (20.47, 3.75, 1.48749),
        (-30.742, d15, None),  # 15
        (-50.5, 0.85, 1.7859),
        (179.821, d17, None),
        (37.947, 6.017, 1.497),
        (-27.466, 0.7, 1.80518),
        (-78.435, 0.1, None),  # 20
        (54.447, 2.974, 1.60311),
        (-106.59, d22, None),  # 22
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
