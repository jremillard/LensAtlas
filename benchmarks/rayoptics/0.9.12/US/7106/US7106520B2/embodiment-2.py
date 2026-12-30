"""Zoom lens, 13 elements, 16.4 to 43.7 mm, f/4 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.82  # no value depends on it

POSITIONS = {  # d8, d13, d16, d22
    1: (43.78, 3.82, 15.4, 37.0),
    2: (25.96, 7.1, 12.11, 42.36),
    3: (12.76, 12.04, 7.18, 50.01),
    4: (4.9, 16.92, 2.3, 60.07),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (-1.0, -2.4974e-05, -2.1336e-09, -1.4338e-10),
    17: (-1.0, -1.5242e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d8, d13, d16, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (36.318, 1.6, 1.7725),  # 1
        (16.009, 9.49, None),
        (385.443, 1.5, 1.713),
        (26.268, 2.66, None),
        (42.801, 2.2, 1.52538),  # 5
        (35.253, 4.06, None),
        (99.923, 3.22, 1.80518),
        (-163.364, d8, None),
        (51.556, 2.82, 1.48749),
        (-43.211, 1.44, None),  # 10
        (36.582, 4.61, 1.48749),
        (-23.153, 1.3, 1.64769),
        (-106.046, d13, None),
        (-51.251, 2.37, 1.80518),
        (-16.159, 1.4, 1.762),  # 15
        (98.084, d16, None),
        (116.716, 0.24, 1.52972),
        (116.716, 4.16, 1.62041),
        (-30.88, 0.1, None),
        (-302.393, 1.3, 1.8061),  # 20
        (22.199, 5.69, 1.48749),
        (-51.46, d22, None),  # 22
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
