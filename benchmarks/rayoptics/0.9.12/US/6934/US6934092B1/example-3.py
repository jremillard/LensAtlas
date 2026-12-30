"""Zoom lens, 4 elements, 1 to 2.65 mm, f/2.85 to 4.53. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d9, d11
    1: (4.48, 0.53, 0.731457),
    2: (0.83, 1.4, 0.727749),
    3: (0.44, 1.65, 0.723059),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-1.66705, 0.0647571, -0.00180043, -0.00771257, 0.00152496),
    8: (0.18795, -0.0378366, -0.042724, 0.0535924, -0.212822),
    9: (20.767, 0.246411, 0.170155, 1.20576, -3.19385),
}  # fmt: skip


def rows(d6, d9, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (2.851, 0.27, 1.719995),  # 1
        (1.458, 0.45, None),
        (2.563, 0.21, 1.693501),
        (1.317, 0.51, None),
        (1.755, 0.4, 1.698947),  # 5
        (2.575, d6, None),
        (0.0, 0.29, None),
        (1.072, 1.33, 1.583126),
        (4.825, d9, None),
        (0.0, 0.83, 1.51633),  # 10
        (0.0, d11, None),  # 11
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
