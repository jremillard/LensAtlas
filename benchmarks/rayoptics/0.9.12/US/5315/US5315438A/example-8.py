"""Zoom lens, 8 elements, 10.3 to 26.2 mm, f/2.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.52  # no value depends on it

POSITIONS = {  # d4, d8, d10, d22
    1: (1.017, 0.8, 9.836, 1.16006),
    2: (5.988, 1.906, 3.759, 1.160077),
    3: (9.853, 0.8, 1.0, 1.160289),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, -0.00077726, -1.0124e-05, -2.6498e-07),
    17: (0.0, -0.00072595, 1.6787e-05, -6.225e-06),
}  # fmt: skip


def rows(d4, d8, d10, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (17.3276, 0.9, 1.84666),  # 1
        (12.533, 0.2331, None),
        (13.0337, 4.3794, 1.6968),
        (972.9636, d4, None),
        (288.8612, 0.7, 1.6968),  # 5
        (10.9586, 1.4672, None),
        (-19.1585, 0.7, 1.617),
        (13.4611, d8, None),
        (21.4719, 1.6, 1.84666),
        (105.6096, d10, None),  # 10
        (0.0, 0.9, None),
        (6.4715, 3.5836, 1.72),
        (-14.2085, 0.3286, None),
        (11.588, 0.8, 1.80518),
        (3.9376, 1.2725, None),  # 15
        (15.0, 2.0547, 1.6935),
        (-157.4456, 4.1674, None),
        (0.0, 1.6, 1.51633),
        (0.0, 4.4, 1.54771),
        (0.0, 0.5, None),  # 20
        (0.0, 0.6, 1.51633),
        (0.0, d22, None),  # 22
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
