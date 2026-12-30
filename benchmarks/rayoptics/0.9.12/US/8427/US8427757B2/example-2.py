"""Zoom lens, 13 elements, 5.11 to 48.86 mm, f/3.87 to 6.79. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.26  # no value depends on it

POSITIONS = {  # d8, d13, d16, d19
    1: (1.0, 15.06, 6.97, 4.13),
    2: (9.54, 6.52, 3.01, 8.09),
    3: (15.58, 0.48, 2.64, 8.46),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, -7.29349e-09, 5.92276e-08, 3.58975e-10),
    6: (0.0, -5.02229e-06, -4.64566e-08, 5.60501e-10),
    7: (0.0, -1.79535e-05, -1.70267e-07, -1.34058e-10),
    9: (-0.062, 0.000877765, 2.30116e-05, -1.30857e-06),
    10: (0.0, -0.000160869, 3.94832e-05, -1.67268e-06),
    14: (1.855, -0.000407126, -1.01307e-05, 1.38015e-07),
    15: (11.561, 2.15113e-05, -7.05366e-06, 4.26788e-07),
    17: (-2.147, -0.0002026, 2.99789e-07, 2.60322e-07),
}  # fmt: skip


def rows(d8, d13, d16, d19):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (98.044, 0.3, 2.00069),  # 1
        (14.655, 2.4, None),
        (0.0, 12.0, 1.90366),
        (0.0, 0.21, None),
        (440.266, 1.66, 1.7432),  # 5
        (-24.067, 0.2, None),
        (15.643, 2.82, 1.497),
        (-38.441, d8, None),
        (-8.106, 0.3, 1.902),
        (9.366, 0.5, None),  # 10
        (15.799, 2.11, 1.94595),
        (-7.459, 0.3, 1.883),
        (17.002, d13, None),
        (9.828, 1.59, 1.61881),
        (-84.989, 0.2, None),  # 15
        (0.0, d16, None),
        (14.941, 3.19, 1.497),
        (-5.741, 0.3, 1.85026),
        (-9.027, d19, None),
        (37844.005, 0.3, 2.00069),  # 20
        (4.119, 2.71, 1.51633),
        (2300.054, 5.44, None),
        (195576.211, 0.3, 1.788),
        (15.551, 2.43, 2.00178),
        (-15.191, 0.2, None),  # 25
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
