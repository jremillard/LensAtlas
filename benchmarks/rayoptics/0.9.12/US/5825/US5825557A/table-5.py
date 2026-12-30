"""Zoom lens, 8 elements, 36 to 101.96 mm, f/3.8 to 10.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d15
    1: (15.2, 10.61),
    2: (9.8, 26.24),
    3: (4.3, 71.32),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (47.184, 0.00017662, 2.2948e-07, 1.7346e-08, -2.4432e-10),
    10: (-141891.0, 0.0001112, 1.3896e-06, -2.5173e-08, 2.1179e-10),
    11: (3.83576, 1.9922e-05, 8.387e-08, -1.1496e-08, 5.8056e-11),
}  # fmt: skip


def rows(d9, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (-19.335, 1.68, 1.62041),  # 1
        (38.336, 1.38, None),
        (13.375, 4.16, 1.48749),
        (-14.742, 1.18, 1.80236),
        (626.493, 0.49, None),  # 5
        (47.611, 2.02, 1.49023),
        (-73.366, 0.1, None),
        (45.184, 3.6, 1.48749),
        (-14.488, d9, None),
        (-978.783, 1.4, 1.49023),  # 10
        (22.706, 0.2, None),
        (18.825, 4.268, 1.5927),
        (-49.343, 2.6485, None),
        (-11.781, 1.3, 1.806),
        (1570.958, d15, None),  # 15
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
