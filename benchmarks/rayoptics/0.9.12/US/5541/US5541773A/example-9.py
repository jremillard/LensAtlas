"""Zoom lens for a compact camera, 6 elements, 39.3 to 87.3 mm, f/3.6 to 8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d12
    1: (15.8994, 8.12),
    2: (8.2564, 26.36),
    3: (3.2397, 53.12),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-7.5417, -0.00022134, 1.6151e-08, 1.0884e-08, -4.1095e-11),
    2: (-11.0283, -0.00018566, 4.6816e-07, 8.1391e-09, -3.6921e-11),
    7: (0.0, -7.8408e-07, -1.3307e-07, 3.4306e-09, -2.1929e-11),
    11: (0.0, 3.2084e-05, -5.9633e-08, 3.2509e-09, -7.0634e-13),
}  # fmt: skip


def rows(d8, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (-584.9799, 1.722, 1.5254),  # 1
        (-301.5062, 5.152, None),
        (-100.3465, 1.786, 1.7495),
        (33.5048, 3.252, 1.51633),
        (-28.8051, 0.667, None),  # 5
        (86.8929, 3.092, 1.50378),
        (-23.6539, 1.149, None),
        (0.0, d8, None),
        (-37.0803, 4.067, 1.61293),
        (-18.1939, 4.4773, None),  # 10
        (-12.4461, 0.993, 1.726),
        (-259.7439, d12, None),  # 12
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
