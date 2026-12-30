"""Zoom lens, 7 elements, 5.95 to 16.9 mm, f/2.87 to 5.23. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.3  # no value depends on it

POSITIONS = {  # d6, d13, d15
    1: (13.52331, 4.31088, 4.176051),
    2: (1.84416, 16.75795, 4.175844),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-1.9643, -4.4432e-05, -1.037e-05, 1.3375e-06, -8.9536e-08),
    14: (15.8196, -0.00045173, 2.2717e-05, -1.5258e-06, 3.3056e-08),
}  # fmt: skip


def rows(d6, d13, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (19.1828, 1.1, 1.834),  # 1
        (7.3466, 1.75, None),
        (-143.678, 1.0, 1.804),
        (10.5443, 0.8, None),
        (10.4893, 2.3, 1.80518),  # 5
        (120.8022, d6, None),
        (0.0, 0.4, None),
        (9.692, 2.0, 1.58313),
        (-22.1432, 0.1, None),
        (7.4756, 2.55, 1.804),  # 10
        (-9.4517, 0.9, 1.69895),
        (3.8988, 0.74, None),
        (0.0, d13, None),
        (25.703, 2.5, 1.58313),
        (-13.609, d15, None),  # 15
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
print(json.dumps(out))
