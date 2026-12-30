"""Zoom lens, 9 elements, 6.5 to 62.6 mm, f/2.8 to 4.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.32  # no value depends on it

POSITIONS = {  # d3, d9, d15, d17
    1: (0.9, 27.0, 8.0, 3.8),
    2: (17.0, 9.1, 10.3, 7.3),
    3: (26.3, 1.5, 27.2, 3.6),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.519, -8.55e-05, -6.39e-06, 4.07e-07, -2.94e-09),
    12: (0.0, 2.03e-05, -6.27e-06, 4.08e-07, -2.32e-09),
    16: (0.0, 6.58e-05, -2.74e-05, 1.36e-06, -3.53e-08),
    17: (0.0, 6.45e-05, -2.94e-05, 1.35e-06, -3.35e-08),
}  # fmt: skip


def rows(d3, d9, d15, d17):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (25.93, 1.0, 1.90366),  # 1
        (17.69, 5.7, 1.58313),
        (-312.64, d3, None),
        (-235.08, 0.9, 1.883),
        (9.25, 3.0, None),  # 5
        (-21.51, 0.9, 1.883),
        (94.67, 0.5, None),
        (25.18, 2.0, 1.92286),
        (-61.09, d9, None),
        (0.0, 0.8, None),  # 10
        (16.74, 2.3, 1.6935),
        (-27.26, 0.2, None),
        (5.85, 3.1, 1.497),
        (15.3, 0.8, 1.78472),
        (4.7, d15, None),  # 15
        (13.75, 1.8, 1.6935),
        (127.03, d17, None),
        (0.0, 0.9, 1.54771),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),  # 20
        (0.0, 0.6, None),  # 21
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
