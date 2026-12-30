"""Zoom lens, 14 elements, 1 to 74.4 mm, f/2.02 to 7.39. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d11, d17, d20
    1: (0.55, 14.76, 0.61, 4.8),
    2: (11.64, 3.67, 4.32, 1.1),
    3: (14.41, 0.9, 0.61, 4.81),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-1.25686, -0.00124495, 0.000222124, -1.85188e-05, 9.86217e-07),
    14: (-1.63632, -0.000461518, 0.000138938, -5.85542e-06, 0.0),
    20: (-54.2386, 0.00437219, -0.00163338, 0.000180053, 0.0),
}  # fmt: skip


def rows(d5, d11, d17, d20):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (21.759, 0.58, 1.84666),  # 1
        (12.014, 2.03, 1.497),
        (-199.617, 0.08, None),
        (12.129, 1.3, 1.804),
        (34.753, d5, None),  # 5
        (10.023, 0.28, 1.883),
        (1.565, 0.72, None),
        (-2.66, 0.28, 1.883),
        (11.367, 0.08, None),
        (5.588, 1.01, 1.94595),  # 10
        (-12.468, d11, None),
        (0.0, 0.24, None),
        (8.486, 1.34, 1.58313),
        (-6.493, 0.09, None),
        (15.221, 1.16, 1.58003),  # 15
        (-4.15, 0.28, 1.92286),
        (-7.171, d17, None),
        (-4.928, 0.73, 1.70141),
        (-2.78, 0.39, 1.58313),
        (9.155, d20, None),  # 20
        (26.583, 0.49, 1.48749),
        (-19.114, 0.08, None),
        (3.489, 0.33, 1.84666),
        (2.192, 0.2, None),
        (3.212, 0.62, 1.6968),  # 25
        (-49.216, 1.1, None),
        (0.0, 1.04, 1.51633),
        (0.0, 1.02, None),  # 28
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
