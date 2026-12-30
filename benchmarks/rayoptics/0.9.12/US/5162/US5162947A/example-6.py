"""Zoom lens, 7 elements, 28.9 to 55 mm, f/3.6 to 6.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d13
    1: (10.15, 8.38),
    2: (6.14, 20.22),
    3: (3.29, 36.2),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, 0.00019804673, 1.1076836e-06, 7.51266e-08),
}  # fmt: skip


def rows(d7, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (-82.758, 1.5, 1.73101),  # 1
        (79.204, 1.13, None),
        (-17.282, 3.28, 1.8061),
        (-17.854, 0.12, None),
        (35.828, 5.18, 1.51633),  # 5
        (-7.863, 1.49, 1.80518),
        (-10.49, d7, None),
        (-28.665, 2.64, 1.80518),
        (-15.537, 3.03, None),
        (-12.41, 1.5, 1.834),  # 10
        (-29.126, 1.66, None),
        (-16.209, 1.5, 1.834),
        (-59.144, d13, None),  # 13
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
