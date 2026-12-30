"""Zoom lens, 7 elements, 5.9 to 16.89 mm, f/3.6 to 5.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.3  # no value depends on it

POSITIONS = {  # d4, d10, d14
    1: (10.373, 5.403, 0.923),
    2: (1.37, 7.547, 4.441),
    3: (1.231, 14.969, 0.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -0.00041223923, -7.7261865e-05, 5.6730025e-06, -4.4555849e-07),
    6: (0.0, -0.00084276431, -2.6657178e-05, -3.7958002e-06, 5.4324697e-08),
    13: (0.0, -0.00031597479, 1.0345993e-07, 3.1414158e-07, -9.3589935e-09),
}  # fmt: skip


def rows(d4, d10, d14):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (17.369, 0.8, 1.95),  # 1
        (4.228, 1.208, None),
        (5.986, 1.161, 1.96771),
        (10.101, d4, None),
        (0.0, 0.0, None),  # 5
        (4.678, 1.972, 1.93741),
        (-8.488, 0.71, 1.6804),
        (3.227, 0.611, None),
        (12.031, 0.75, 1.6166),
        (-51.127, d10, None),  # 10
        (-10.276, 0.7, 1.96316),
        (-23.992, 0.1, None),
        (13.168, 1.986, 1.68942),
        (-11.674, d14, None),
        (0.0, 0.5, 1.54426),  # 15
        (0.0, 0.5, None),
        (0.0, 0.5, 1.5168),
        (0.0, 0.8, None),  # 18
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
