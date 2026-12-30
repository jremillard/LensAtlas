"""Zoom lens, 8 elements, 39 to 200.59 mm, f/5 to 12.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d10, d14
    1: (2.5, 4.0, 16.15, 9.478611),
    2: (13.02, 4.0, 5.62, 52.13607),
    3: (13.05, 0.5, 9.09, 40.80139),
    4: (17.45, 0.5, 4.69, 84.69714),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, 7.7245e-05, -2.1237e-07, 0.0),
    11: (0.0, 3.9287e-05, -1.141e-06, 1.2382e-08),
    12: (0.0, -7.32e-05, -7.7701e-07, -6.145e-10),
}  # fmt: skip


def rows(d4, d7, d10, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (-23.981, 1.5, 1.84666),  # 1
        (-38.181, 0.1, None),
        (39.917, 3.0, 1.618),
        (-50.453, d4, None),
        (-27.082, 1.0, 1.804),  # 5
        (11.869, 2.62, 1.84666),
        (36.166, d7, None),
        (13.099, 1.0, 1.84666),
        (8.712, 5.1, 1.58913),
        (-21.741, d10, None),  # 10
        (135.888, 2.9, 1.58547),
        (-39.004, 3.47, None),
        (-10.128, 1.5, 1.72916),
        (266.244, d14, None),  # 14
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
