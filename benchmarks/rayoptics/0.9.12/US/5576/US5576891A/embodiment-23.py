"""Zoom lens, 7 elements, 39.161 to 102.027 mm, f/4.6 to 9.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d15
    1: (15.51, 7.423192),
    2: (7.48, 30.41558),
    3: (2.5, 67.56539),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-1.3279, -3.19583e-06, -6.80721e-08, 4.78853e-09, -5.41071e-11),
    10: (-138.07521, 1.33881e-05, 2.41135e-07, -1.01457e-09, -5.46551e-11),
    11: (-0.28454, 3.90236e-06, 1.78823e-07, 8.07859e-10, -6.49043e-11),
}  # fmt: skip


def rows(d9, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (17.871, 1.94, 1.58144),  # 1
        (46.71, 2.12, None),
        (-16.292, 1.5, 1.883),
        (20.761, 0.1, None),
        (19.169, 3.82, 1.58913),  # 5
        (-21.502, 0.46, None),
        (64.521, 3.46, 1.58313),
        (-17.07, 0.5, None),
        (0.0, d9, None),
        (-182.11, 3.4, 1.70154),  # 10
        (-20.394, 1.56, None),
        (-17.163, 1.5, 1.7433),
        (845.824, 4.02, None),
        (-16.032, 1.8, 1.5168),
        (-62.87, d15, None),  # 15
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
