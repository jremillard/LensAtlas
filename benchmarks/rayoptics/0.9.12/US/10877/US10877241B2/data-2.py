"""Zoom lens, 17 elements, 72.1 to 194.99 mm, f/2.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 435.8  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d14, d17, d26, d28, d32
    1: (4.31, 19.53, 8.25, 5.19, 11.57, 22.75, 13.163584),
    2: (38.33, 8.61, 9.68, 3.76, 8.99, 19.36, 19.134271),
    3: (65.15, 2.19, 12.28, 1.16, 0.99, 23.75, 22.762089),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0, -1.53384e-06, -6.47368e-11, 1.02903e-12, 1.95023e-14),
    14: (0.0, 2.54451e-08, -2.08371e-09, 6.969e-12, 6.62087e-15),
    31: (-1.53025, -3.08663e-06, 1.48626e-08, -5.30224e-11, 5.71026e-14),
    32: (0.0, -4.22388e-06, 9.26149e-09, -3.61802e-11, 3.18024e-14),
}  # fmt: skip


def rows(d6, d11, d14, d17, d26, d28, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, index."""
    return [
        (92.123, 7.6, 1.53775),  # 1
        (395.909, 0.2, None),
        (104.477, 2.8, 1.6134),
        (50.193, 0.1, None),
        (50.367, 13.35, 1.43387),  # 5
        (2020.071, d6, None),
        (-541.6, 1.6, 1.76385),
        (63.772, 3.76, None),
        (-70.848, 1.4, 1.59522),
        (66.96, 3.06, 1.85478),  # 10
        (532.626, d11, None),
        (0.0, 0.5, None),
        (45.242, 7.06, 1.497),
        (-75.602, d14, None),
        (-32.197, 1.5, 1.54072),  # 15
        (53.953, 3.21, 1.84666),
        (569.16, d17, None),
        (162.344, 3.95, 1.59349),
        (-60.414, 0.15, None),
        (304.624, 1.6, 2.0509),  # 20
        (32.443, 7.52, 1.497),
        (-79.721, 0.15, None),
        (43.634, 4.5, 1.59551),
        (393.6, 0.15, None),
        (62.576, 4.15, 1.59349),  # 25
        (-376.353, d26, None),
        (160.904, 1.1, 1.59522),
        (24.26, d28, None),
        (-255.241, 3.39, 1.85478),
        (-61.402, 3.68, None),  # 30
        (-24.292, 2.0, 1.497),
        (-86.058, d32, None),  # 32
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
