"""Zoom lens, 6 elements, 39.214 to 114.265 mm, f/4.76 to 11.17. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d12
    1: (11.19, 10.25),
    2: (4.91, 35.18),
    3: (1.55, 74.05),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (8.723, 9.14303e-05, 5.13349e-07, 1.20666e-08, -3.54748e-10, 3.432e-14),
    9: (-7.567, 6.41926e-05, 7.80941e-07, -9.78766e-10, 1.16969e-10, 0.0),
    10: (0.0, -3.36938e-05, 6.53076e-07, -2.1619e-08, 3.17099e-10, 0.0),
}  # fmt: skip


def rows(d6, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (0.0, 1.45, 1.6935),  # 1
        (93.984, 3.72, None),
        (186.818, 1.7, 1.68893),
        (21.234, 7.63, 1.61272),
        (-14.28, 1.0, None),  # 5
        (0.0, d6, None),
        (573.34, 1.7, 1.618),
        (40.656, 0.5, None),
        (72.595, 4.05, 1.54072),
        (-35.555, 4.09, None),  # 10
        (-9.472, 1.52, 1.6968),
        (-39.458, d12, None),  # 12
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
