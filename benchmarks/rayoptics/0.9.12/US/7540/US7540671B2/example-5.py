"""Zoom lens, 7 elements, 4.7 to 13 mm, f/2.8 to 5.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.24  # no value depends on it

POSITIONS = {  # d3, d9, d11, d15
    1: (5.47, 0.74, 0.74, 0.711711),
    2: (2.88, 0.35, 3.72, 0.663934),
    3: (0.18, 1.39, 5.38, 0.652256),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (19.399, -0.000952491, 4.99e-05, 1.01862e-05),
    3: (-14.812, -0.000897149, 4.01691e-06, 1.68687e-05),
    5: (19.348, -0.00482828, 0.000806209, -0.000199532),
    7: (-1.011, 0.0074748, -0.000260867, 8.69323e-05),
    9: (-9.73, 0.039118, -0.00430584, 0.00154137),
    11: (-5.28, 0.0120789, -0.000805017, 1.88007e-06),
    13: (-1.512, 0.000120543, -0.000173187, 5.42052e-06),
}  # fmt: skip


def rows(d3, d9, d11, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (-15.253, 0.6, 1.6935),  # 1
        (4.141, 0.96, 1.68893),
        (12.214, d3, None),
        (0.0, 0.1, None),
        (9.919, 0.68, 1.497),  # 5
        (-11.002, 0.1, None),
        (3.141, 1.33, 1.7432),
        (-6.83, 0.62, 1.68893),
        (3.671, d9, None),
        (11.08, 1.06, 1.68893),  # 10
        (3.943, d11, None),
        (-13.947, 1.11, 1.68893),
        (-4.584, 1.69, None),
        (0.0, 0.5, 1.51633),
        (0.0, d15, None),  # 15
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
