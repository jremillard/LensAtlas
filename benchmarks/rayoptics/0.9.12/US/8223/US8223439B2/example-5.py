"""Zoom lens, 12 elements, 8.6 to 15.01 mm, f/4.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.43  # no value depends on it

POSITIONS = {  # d9, d23
    1: (13.27, 39.991409),
    2: (6.73, 47.1811),
    3: (2.01, 56.236224),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    22: (0.0, -1.80715e-05, -1.97404e-08, -4.11291e-11, -2.64822e-13),
}  # fmt: skip


def rows(d9, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (62.0, 2.6, 1.804),  # 1
        (18.1, 15.87, None),
        (44.27, 1.8, 1.804),
        (15.51, 5.29, None),
        (-37.971, 1.26, 1.497),  # 5
        (13.995, 7.0, 1.8061),
        (-39.484, 1.63, None),
        (-21.577, 1.3, 1.883),
        (-953.223, d9, None),
        (0.0, 0.3, None),  # 10
        (21.1, 2.0, 1.6727),
        (-139.71, 0.99, None),
        (0.0, 1.99, None),
        (-32.692, 0.84, 1.883),
        (13.413, 3.31, 1.5927),  # 15
        (-68.214, 0.28, None),
        (34.223, 4.6, 1.48749),
        (-10.556, 1.12, 1.8061),
        (-104.234, 0.22, None),
        (103.46, 4.97, 1.497),  # 20
        (-15.066, 0.33, None),
        (123.95, 2.43, 1.58313),
        (-42.35, d23, None),  # 23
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
