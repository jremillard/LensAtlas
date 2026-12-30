"""Zoom lens, 13 elements, 5.11 to 48.9 mm, f/3.86 to 6.78. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.26  # no value depends on it

POSITIONS = {  # d8, d13, d16, d19, d22
    1: (1.0, 14.95, 6.8, 3.8, 5.33),
    2: (9.75, 6.2, 3.91, 7.65, 4.37),
    3: (15.45, 0.5, 2.61, 7.89, 5.43),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 4.08365e-06, 5.17406e-08, 2.22417e-10, 2.12705e-11),
    6: (0.0, -4.32928e-06, -5.24774e-08, 6.55711e-11, 2.94461e-11),
    7: (0.0, -2.29882e-05, -2.03046e-07, 1.91331e-10, 0.0),
    9: (-0.085, 0.00103582, -1.5751e-05, 7.51298e-07, 0.0),
    10: (0.0, 3.10614e-05, -1.13333e-05, 1.58328e-06, 0.0),
    14: (1.644, -0.000384939, -7.9187e-06, 1.71326e-07, 0.0),
    15: (13.037, -5.2715e-06, -5.2382e-06, 3.46276e-07, 0.0),
    17: (2.464, -0.000391665, 1.93076e-06, 3.20533e-07, 0.0),
}  # fmt: skip


def rows(d8, d13, d16, d19, d22):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (144.713, 0.3, 2.00069),  # 1
        (15.373, 2.4, None),
        (0.0, 12.0, 1.90366),
        (0.0, 0.21, None),
        (-519.667, 1.55, 1.7432),  # 5
        (-21.983, 0.2, None),
        (14.351, 2.87, 1.497),
        (-49.272, d8, None),
        (-8.093, 0.3, 1.902),
        (9.069, 0.5, None),  # 10
        (13.804, 2.16, 1.94595),
        (-7.553, 0.3, 1.883),
        (15.001, d13, None),
        (10.069, 1.59, 1.61881),
        (-55.951, 0.2, None),  # 15
        (0.0, d16, None),
        (12.314, 3.35, 1.497),
        (-5.221, 0.3, 1.85026),
        (-8.79, d19, None),
        (-191.069, 0.3, 2.00069),  # 20
        (4.058, 2.56, 1.51633),
        (14.587, d22, None),
        (17.157, 0.3, 1.788),
        (8.163, 3.15, 2.00069),
        (-22.988, 0.2, None),  # 25
        (0.0, 0.5, 1.5488),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.5168),
        (0.0, 0.37, None),  # 29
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
