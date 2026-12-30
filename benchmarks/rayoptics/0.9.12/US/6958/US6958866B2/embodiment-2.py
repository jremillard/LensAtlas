"""Zoom lens, 9 elements, 38.9 to 196.13 mm, f/5.6 to 12.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d12, d16
    1: (2.83, 17.57, 8.860794),
    2: (17.0, 8.38, 45.829074),
    3: (27.92, 4.24, 81.008856),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, -1.207e-05, -3.4901e-07, 0.0),
    13: (0.0, -2.5346e-05, -1.3073e-06, 1.8125e-08),
    14: (0.0, -0.00015353, -1.3955e-06, 9.634e-09),
}  # fmt: skip


def rows(d4, d12, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (-31.546, 1.5, 1.84666),  # 1
        (-43.635, 0.1, None),
        (31.99, 3.18, 1.48749),
        (-95.898, d4, None),
        (-15.467, 1.16, 1.804),  # 5
        (11.478, 2.97, 1.84666),
        (-103.478, 0.06, None),
        (56.759, 0.8, 1.84666),
        (11.07, 3.77, 1.58913),
        (-19.7, 1.0, None),  # 10
        (85.211, 4.5, 1.58913),
        (-21.548, d12, None),
        (-143.713, 3.6, 1.58547),
        (-26.872, 2.07, None),
        (-10.674, 1.5, 1.72916),  # 15
        (127.604, d16, None),  # 16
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
