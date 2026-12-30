"""Zoom lens, 5 elements, 35.85 to 68 mm, f/4.5 to 8.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d9
    1: (8.47, 11.35),
    2: (5.24, 23.58),
    3: (3.07, 39.13),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.00078071698, -3.8820565e-06, 4.2306964e-08, 0.0),
    2: (0.0, -0.0008932763, -1.5051096e-06, 7.3608431e-08, 0.0),
    5: (0.0, 0.00011275623, 2.5817645e-06, -2.2261271e-08, 0.0),
    6: (0.0, -2.9921502e-05, 1.775343e-06, -4.1314155e-08, 4.9999999e-10),
    9: (0.0, -5.9862508e-05, 5.7075458e-07, -5.4521998e-09, 1.9963241e-11),
}  # fmt: skip


def rows(d5, d9):
    """Surfaces 1 to 9: radius (0 is flat), thickness, index."""
    return [
        (27.076, 1.7, 1.80518),  # 1
        (17.353, 2.54, None),
        (23.11, 3.5, 1.51633),
        (-10.0, 1.5, 1.62004),
        (-12.606, d5, None),  # 5
        (-16.804, 2.5, 1.58547),
        (-12.012, 4.3, None),
        (-10.0, 1.8, 1.7725),
        (-129.785, d9, None),  # 9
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
