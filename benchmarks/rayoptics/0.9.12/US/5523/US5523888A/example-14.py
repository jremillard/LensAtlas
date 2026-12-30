"""Zoom lens, 10 elements, 28.8 to 101.55 mm, f/4.6 to 9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d14, d20
    1: (14.44, 0.8, 9.84, 6.868045),
    2: (10.4, 3.99, 3.56, 27.434588),
    3: (1.03, 8.73, 0.33, 55.344828),
}

ASPHERES = {  # surface: K, A4, A6, A8
    9: (4.289, -9.288e-05, -5.863e-07, -1.682e-08),
    13: (1.209, 1.54e-05, 2.439e-07, 1.04e-08),
    14: (-0.004117, 7.248e-06, 1.622e-08, 7.433e-09),
}  # fmt: skip


def rows(d4, d7, d14, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (-134.92, 1.2, 1.77249),  # 1
        (26.1, 1.12, None),
        (31.65, 2.8, 1.84665),
        (185.2, d4, None),
        (19.39, 0.9, 1.84665),  # 5
        (13.24, 3.5, 1.48749),
        (-40.18, d7, None),
        (0.0, 2.58, None),
        (-25.05, 2.04, 1.80518),
        (-105.85, 0.32, None),  # 10
        (-46.68, 6.69, 1.63853),
        (-12.71, 0.5, None),
        (-19.02, 2.0, 1.49171),
        (-14.66, d14, None),
        (-32.57, 2.7, 1.80518),  # 15
        (-18.94, 1.34, None),
        (-30.58, 1.3, 1.77249),
        (-432.78, 5.47, None),
        (-13.62, 1.5, 1.77249),
        (-61.42, d20, None),  # 20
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
