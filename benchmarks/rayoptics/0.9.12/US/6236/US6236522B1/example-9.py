"""Zoom lens, 6 elements, 39.141 to 116.399 mm, f/4.63 to 10.78. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d11, d13
    1: (2.0, 2.983, 15.362, 9.654974),
    2: (4.635, 7.11, 7.213, 31.681385),
    3: (9.252, 9.587, 2.0, 69.26784),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.5471, 7.3179e-05, 3.4311e-07, -3.169e-09, 5.2761e-11),
    12: (-1.1762, 1.7941e-05, 1.1873e-07, -1.238e-09, 2.2509e-12),
}  # fmt: skip


def rows(d4, d7, d11, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (-45.8043, 1.8, 1.78472),  # 1
        (-13020.0, 0.15, None),
        (22.6851, 2.3, 1.51823),
        (100.1938, d4, None),
        (25.7444, 2.1, 1.6727),  # 5
        (124.6226, 0.9, None),
        (0.0, d7, None),
        (-15.5516, 1.6, 1.78472),
        (-22.1916, 3.5304, None),
        (167.7255, 3.8, 1.497),  # 10
        (-16.9846, d11, None),
        (-14.2854, 1.9, 1.497),
        (87.4736, d13, None),  # 13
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
