"""Zoom lens, 17 elements, 16.48 to 33.94 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 0.82  # no value depends on it

POSITIONS = {  # d8, d17, d22, d28, d30
    1: (29.064, 2.0, 14.725, 4.371, 18.026621),
    2: (8.952, 9.683, 7.042, 14.839, 19.051185),
    3: (0.5, 15.225, 1.5, 28.037, 18.016696),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.0, 1.16094e-05, -9.0642e-09, 2.81639e-12, 2.24774e-15),
    2: (-0.8697, -1.18813e-05, 5.68936e-08, -9.29931e-11, 2.59824e-14),
    4: (0.0, 2.67754e-05, -6.40784e-09, -5.02628e-11, 2.60885e-13),
    9: (0.0, -2.85903e-06, -6.88788e-09, 0.0, 0.0),
    14: (0.0, -4.52862e-06, 3.83779e-09, -2.2524e-11, 7.59629e-14),
    25: (0.0, 4.32494e-06, 5.82097e-09, -4.56687e-11, 3.78592e-14),
    29: (0.0, 9.68518e-06, -2.01079e-08, 1.31643e-11, -2.09414e-15),
    30: (0.0, 8.93441e-06, -2.66479e-08, 2.359e-11, -9.65459e-15),
}  # fmt: skip


def rows(d8, d17, d22, d28, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (132.5982, 2.0, 1.8208),  # 1
        (19.32271, 7.442, None),
        (160.87743, 2.0, 1.90043),
        (32.91214, 9.741, None),
        (-38.07464, 2.0, 1.49782),  # 5
        (561.24096, 0.15, None),
        (73.09225, 5.033, 2.001),
        (-129.44599, d8, None),
        (40.27118, 7.618, 1.58313),
        (-22.79658, 1.5, 1.6516),  # 10
        (-37.12857, 2.061, None),
        (-39.173, 1.5, 1.51742),
        (1874.5254, 1.776, None),
        (51.35062, 1.5, 1.79504),
        (28.77558, 8.221, 1.48749),  # 15
        (-23.13956, 1.5, 1.68893),
        (-31.27181, d17, None),
        (0.0, 4.0, None),
        (-105.52859, 1.5, 1.744),
        (25.92479, 2.859, 1.80244),  # 20
        (69.72964, 1.0, None),
        (0.0, d22, None),
        (65.71858, 10.859, 1.49782),
        (-19.28535, 1.5, 1.88202),
        (-31.97958, 0.15, None),  # 25
        (89.97758, 1.5, 1.90043),
        (24.75006, 11.838, 1.49782),
        (-103.72759, d28, None),
        (-135.0, 4.892, 1.7725),
        (-59.90604, d30, None),  # 30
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
