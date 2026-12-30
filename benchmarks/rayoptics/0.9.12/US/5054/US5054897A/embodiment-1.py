"""Video lens, 7 elements, 9 to 18 mm, f/2 to 2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.45  # no value depends on it

POSITIONS = {  # d6, d15
    1: (16.902, 12.89388),
    2: (8.116, 16.00062),
    3: (1.902, 20.39461),
}

ASPHERES = {  # surface: K, A4
    4: (-0.49257, -1.1008e-05),
    6: (-28.0908, 1.3418e-07),
    10: (0.013904, -1.4912e-05),
    13: (0.03031, 6.0161e-05),
}  # fmt: skip


def rows(d6, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (17.586, 1.2, 1.834),  # 1
        (8.356, 3.56, None),
        (-61.69, 1.7, 1.491),
        (12.183, 0.84, None),
        (12.706, 2.5, 1.585),  # 5
        (97.396, d6, None),
        (0.0, 1.5, None),
        (111.295, 2.1, 1.7725),
        (-28.67, 0.2, None),
        (8.34, 4.8, 1.491),  # 10
        (-30.709, 0.55, None),
        (-17.654, 2.36, 1.585),
        (7.352, 1.31, None),
        (16.555, 2.7, 1.48749),
        (-14.369, d15, None),  # 15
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
