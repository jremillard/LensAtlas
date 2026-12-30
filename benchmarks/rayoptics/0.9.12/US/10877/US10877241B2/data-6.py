"""Zoom lens, 17 elements, 72.1 to 242 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 435.8  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d14, d17, d26, d28, d32
    1: (3.46, 12.51, 8.42, 8.4, 16.43, 15.76, 12.929542),
    2: (32.63, 5.48, 10.23, 2.93, 11.25, 19.04, 25.539416),
    3: (67.15, 2.18, 11.7, 1.19, 0.99, 21.77, 36.647022),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0, -2.82386e-06, 5.45386e-10, 2.61241e-13, 0.0),
    31: (-0.685718, 1.18463e-05, -4.36599e-08, 1.96981e-10, -3.56383e-13),
    32: (0.0, 4.87876e-06, -3.64063e-08, 1.22101e-10, -1.89877e-13),
}  # fmt: skip


def rows(d6, d11, d14, d17, d26, d28, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, index."""
    return [
        (85.09, 7.09, 1.497),  # 1
        (648.938, 0.2, None),
        (96.342, 2.3, 1.6134),
        (48.182, 0.1, None),
        (48.446, 9.55, 1.43875),  # 5
        (396.637, d6, None),
        (7278.577, 1.1, 1.59522),
        (51.556, 3.17, None),
        (-67.171, 1.1, 1.76385),
        (45.239, 3.44, 1.85478),  # 10
        (586.447, d11, None),
        (0.0, 0.5, None),
        (38.811, 6.38, 1.497),
        (-92.638, d14, None),
        (-37.886, 1.2, 1.66235),  # 15
        (106.371, 2.67, 1.84666),
        (-151.985, d17, None),
        (155.546, 3.15, 1.51742),
        (-64.875, 0.15, None),
        (779.19, 1.2, 2.0509),  # 20
        (35.606, 5.26, 1.51742),
        (-87.387, 0.15, None),
        (63.73, 3.28, 1.51742),
        (-290.872, 0.15, None),
        (41.742, 4.4, 1.51742),  # 25
        (-419.385, d26, None),
        (154.181, 1.0, 1.59282),
        (23.949, d28, None),
        (-81.913, 3.19, 1.85478),
        (-38.811, 6.77, None),  # 30
        (-20.043, 1.8, 1.58313),
        (-54.835, d32, None),  # 32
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
