"""Zoom lens, 8 elements, 39.9 to 152 mm, f/5 to 12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d10, d14
    1: (1.3, 17.0189, 11.265404),
    2: (5.7231, 10.903, 26.677748),
    3: (13.8726, 5.4539, 49.25528),
    4: (23.2642, 0.8, 73.648119),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (8.1298, -3.3257e-05, 5.7195e-07, -2.8183e-09, 5.8819e-10),
    11: (0.0, 3.0266e-05, -2.8135e-07, 7.8161e-09, -1.2159e-10),
    12: (0.0, -1.2413e-05, -4.7288e-07, 9.4495e-09, -1.3066e-10),
}  # fmt: skip


def rows(d3, d10, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (44.7195, 3.5, 1.497),  # 1
        (-34.8488, 0.8, 1.8061),
        (-63.1956, d3, None),
        (-15.7708, 0.8, 1.8061),
        (6.6332, 3.5, 1.74077),  # 5
        (-31.9168, 1.0, None),
        (0.0, 1.75, None),
        (75.5596, 3.7, 1.5145),
        (-7.2147, 0.8, 1.69895),
        (-10.6354, d10, None),  # 10
        (-216.2687, 2.9, 1.68893),
        (-33.118, 4.45, None),
        (-11.9712, 1.0, 1.755),
        (1000.0, d14, None),  # 14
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
