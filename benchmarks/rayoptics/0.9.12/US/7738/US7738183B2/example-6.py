"""Zoom lens, 7 elements, 4.69 to 21.6 mm, f/2.56 to 5.97. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.23  # no value depends on it

POSITIONS = {  # d4, d12, d14, d16
    1: (20.87, 3.36, 5.08, 0.500118),
    2: (5.51, 14.14, 4.61, 0.490169),
    3: (2.03, 25.79, 3.27, 0.471435),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.66441, 0.000893016, 1.53043e-06, -7.01058e-08, 1.73458e-09),
    8: (-0.342295, -2.59129e-05, 5.83696e-07, -6.75585e-08, 7.25435e-11),
}  # fmt: skip


def rows(d4, d12, d14, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (27.325, 1.8, 1.883),  # 1
        (5.347, 2.55, None),
        (9.218, 1.75, 1.92286),
        (15.325, d4, None),
        (0.0, 0.4, None),  # 5
        (9.34, 1.5, 1.48749),
        (31.471, 0.1, None),
        (6.49, 2.5, 1.83307),
        (-11.055, 0.85, 1.8061),
        (4.668, 0.7, None),  # 10
        (16.282, 1.3, 1.53172),
        (-21.966, d12, None),
        (21.183, 1.2, 1.83307),
        (-588.189, d14, None),
        (0.0, 1.0, 1.51633),  # 15
        (0.0, d16, None),  # 16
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
