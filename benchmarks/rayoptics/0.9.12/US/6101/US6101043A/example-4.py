"""Zoom lens, 10 elements, 5.1 to 29.5 mm, f/2.9 to 4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.26  # no value depends on it

POSITIONS = {  # d5, d10, d14, d18, d20
    1: (0.5, 9.983, 5.144, 1.0, 4.044692),
    2: (5.897, 4.586, 2.684, 3.459, 4.034031),
    3: (9.983, 0.5, 0.2, 5.944, 4.051848),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, 0.00040767, -3.4613e-05, 1.4147e-06, 0.0),
    10: (0.0, 0.00018081, -9.4386e-06, -4.6661e-07, 7.9702e-08),
    12: (0.0, 2.7751e-05, -2.9005e-05, 5.8934e-06, -4.2363e-07),
    14: (0.0, 0.0001106, -3.7336e-06, 5.3196e-08, 3.6713e-08),
    17: (0.0, -0.00065248, -1.722e-05, -1.8944e-06, 0.0),
    18: (0.0, 0.0014749, 6.0592e-05, 9.4892e-07, 0.0),
}  # fmt: skip


def rows(d5, d10, d14, d18, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (43.378, 0.8, 1.8335),  # 1
        (21.278, 3.321, 1.60311),
        (-69.047, 0.1, None),
        (13.046, 1.674, 1.713),
        (22.328, d5, None),  # 5
        (22.712, 0.65, 1.7725),
        (5.535, 2.79, None),
        (-7.538, 0.7, 1.7725),
        (7.065, 1.428, 1.84666),
        (-50.971, d10, None),  # 10
        (0.0, 0.5, None),
        (11.185, 1.63, 1.6968),
        (-17.692, 0.6, 1.84666),
        (325.535, d14, None),
        (5.637, 3.627, 1.6228),  # 15
        (-21.578, 0.509, None),
        (116.0, 1.0, 1.84666),
        (9.196, d18, None),
        (0.0, 3.4, 1.5168),
        (0.0, d20, None),  # 20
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
