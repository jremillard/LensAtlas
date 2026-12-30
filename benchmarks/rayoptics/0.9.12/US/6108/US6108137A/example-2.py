"""Zoom lens for a compact camera, 7 elements, 23.1 to 43.65 mm, f/3.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10, d14
    1: (1.2009, 6.5334, 6.4276),
    2: (3.063, 4.6433, 10.2266),
    3: (4.4126, 2.727, 15.9475),
    4: (5.4909, 1.1237, 23.0092),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (1.5603, 0.000178012, 6.8221e-07, 3.37043e-10, 8.14521e-11),
    11: (2.7882, 0.000106766, 1.96526e-07, -1.98577e-09, 4.289e-11),
}  # fmt: skip


def rows(d4, d10, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (-17.9278, 0.9, 1.834),  # 1
        (-31.4473, 0.1, None),
        (18.145, 3.05, 1.48749),
        (-27.4423, d4, None),
        (0.0, 2.226, None),  # 5
        (-10.3613, 3.0, 1.62041),
        (-20.9447, 0.75, None),
        (30.5367, 1.5, 1.80518),
        (14.5636, 3.8, 1.6968),
        (-14.3256, d10, None),  # 10
        (-28.9565, 2.0, 1.80518),
        (-23.0685, 2.25, None),
        (-10.737, 0.9, 1.6968),
        (133.4647, d14, None),  # 14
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
print(json.dumps(out))
