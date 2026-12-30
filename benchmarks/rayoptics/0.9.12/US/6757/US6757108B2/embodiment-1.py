"""Zoom lens, 8 elements, 29 to 77 mm, f/3.3 to 5.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d16
    1: (32.48, 44.98388),
    2: (18.1, 55.25187),
    3: (1.2, 87.31347),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (0.0, -1.5736e-05, -2.5379e-08, 2.4583e-11, -3.5828e-13, 3.3124e-16),
}  # fmt: skip


def rows(d8, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (51.341, 1.2, 1.70154),  # 1
        (18.959, 5.6, None),
        (40.514, 1.0, 1.6485),
        (20.927, 4.22, None),
        (33.704, 4.02, 1.78472),  # 5
        (102.71, 0.2, None),
        (93.259, 1.8, 1.52538),
        (57.389, d8, None),
        (32.433, 2.83, 1.61272),
        (-1700.364, 0.1, None),  # 10
        (21.428, 3.08, 1.61405),
        (80.609, 2.83, None),
        (-143.585, 6.75, 1.71736),
        (16.357, 1.04, None),
        (29.457, 5.0, 1.51742),  # 15
        (-35.348, d16, None),  # 16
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
