"""Zoom lens, 5 elements, 3.6 to 10.8 mm, f/2.8 to 4.87. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.18  # no value depends on it

POSITIONS = {  # d3, d6, d8, d12
    1: (4.4, 0.44, 0.94, 0.551637),
    2: (2.18, 0.53, 3.07, 0.474853),
    3: (0.26, 1.07, 4.46, 0.363152),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, -0.00672926, 0.00115286, -5.2679e-05),
    3: (0.0, -0.0088981, 0.00148887, 5.88055e-05),
    5: (-1.007, 0.00159735, -0.00261339, 0.0),
    6: (0.0, 0.0308596, -0.010271, 0.0016186),
    8: (-0.405, -0.00612497, 0.024745, -0.00485178),
    10: (-1.024, -0.00106816, -0.000643565, 5.39028e-06),
}  # fmt: skip


def rows(d3, d6, d8, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (-54.769, 0.5, 1.6935),  # 1
        (3.126, 0.7, 1.84666),
        (3.947, d3, None),
        (0.0, -0.06, None),
        (1.992, 1.21, 1.497),  # 5
        (-2.932, d6, None),
        (15.805, 0.5, 1.60687),
        (1.891, d8, None),
        (-4.095, 0.73, 1.84666),
        (-3.011, 2.47, None),  # 10
        (0.0, 0.5, 1.51633),
        (0.0, d12, None),  # 12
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
