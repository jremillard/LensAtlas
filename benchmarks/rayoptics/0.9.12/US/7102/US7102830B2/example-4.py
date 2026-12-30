"""Zoom lens, 7 elements, 4.514 to 12.895 mm, f/2.65 to 4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.23  # no value depends on it

POSITIONS = {  # d4, d11, d13
    1: (12.84566, 2.30037, 1.42364),
    2: (4.45276, 7.93048, 1.21243),
    3: (1.5, 13.4211, 0.99032),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -0.00076649, 6.5573e-06, -1.8311e-06),
    6: (0.0, -0.0010316, -2.0895e-05, -8.5826e-06),
    13: (0.0, 5.0482e-05, -1.2128e-05, 3.1814e-07),
}  # fmt: skip


def rows(d4, d11, d13):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (142.2438, 0.7, 1.7432),  # 1
        (5.0719, 1.8861, None),
        (8.4186, 1.8, 1.84666),
        (15.1677, d4, None),
        (0.0, 1.2, None),  # 5
        (3.6066, 2.0, 1.7432),
        (15.0, 0.6, 1.801),
        (3.0941, 0.5, None),
        (10.1001, 1.3, 1.7725),
        (-7.0, 0.6, 1.84666),  # 10
        (-21.2519, d11, None),
        (19.9825, 1.8, 1.48749),
        (-15.63, d13, None),
        (0.0, 0.8, 1.51633),
        (0.0, 1.5, 1.54771),  # 15
        (0.0, 0.8, None),
        (0.0, 0.75, 1.51633),
        (0.0, 1.2098, None),  # 18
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
