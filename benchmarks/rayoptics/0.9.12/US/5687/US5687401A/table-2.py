"""Zoom lens, 8 elements, 39.145 to 111.572 mm, f/4 to 5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d12, d16
    1: (1.575, 1.661, 18.35, 7.0),
    2: (11.652, 1.218, 8.717, 26.136),
    3: (17.377, 2.462, 1.747, 57.526),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (35.484, -0.0002994, 1.634e-06, -2.508e-08, -7.12e-11),
    10: (-43.497, -5.346e-05, 2.013e-07, 6.173e-09, -7.633e-11),
    13: (-0.089, 1.807e-06, -1.004e-08, 1.698e-09, -9.591e-12),
    14: (0.865, 1.629e-06, -1.946e-08, 1.739e-09, -5.075e-12),
}  # fmt: skip


def rows(d4, d7, d12, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (22.947, 1.1, 1.83769),  # 1
        (17.194, 0.1, None),
        (16.907, 3.183, 1.67383),
        (44.167, d4, None),
        (234.183, 0.8, 1.83918),  # 5
        (8.684, 3.674, 1.84666),
        (58.173, d7, None),
        (0.0, 3.377, None),
        (-48.324, 2.678, 1.79644),
        (32.837, 0.1, None),  # 10
        (39.986, 5.581, 1.65439),
        (-12.238, d12, None),
        (-27.973, 3.53, 1.84666),
        (-19.303, 1.365, None),
        (-15.546, 1.5, 1.6968),  # 15
        (267.515, d16, None),  # 16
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
