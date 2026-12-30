"""Zoom lens, 10 elements, 38.12 to 107.19 mm, f/3.73 to 8.28. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d14, d20
    1: (1.24, 3.5, 13.81, 6.779577),
    2: (9.49, 6.22, 3.86, 35.52505),
    3: (13.06, 6.01, 1.06, 53.31812),
}

ASPHERES = {  # surface: K, A2, A4, A6, A8
    14: (0.0, -3.20745e-05, 4.45969e-05, 2.48125e-07, -2.33496e-09),
}  # fmt: skip


def rows(d4, d7, d14, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (-34.798, 1.2, 1.80518),  # 1
        (-84.318, 0.15, None),
        (35.591, 1.9, 1.713),
        (-86.953, d4, None),
        (-37.32, 1.2, 1.60311),  # 5
        (-32.03, 0.7, None),
        (0.0, d7, None),
        (-16.527, 0.8, 1.60311),
        (26.302, 0.95, None),
        (19.051, 2.5, 1.80518),  # 10
        (512.458, 1.48, None),
        (25.542, 1.0, 1.84666),
        (10.34, 5.2, 1.58313),
        (-19.055, d14, None),
        (-23.107, 2.6, 1.84666),  # 15
        (-17.072, 0.2, None),
        (-22.179, 1.3, 1.6968),
        (-175.187, 3.69, None),
        (-20.279, 1.5, 1.6968),
        (-76.626, d20, None),  # 20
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
                coefs=[*terms],  # starts with r^2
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
