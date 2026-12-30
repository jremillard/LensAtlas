"""Zoom lens, 7 elements, 5.4 to 12 mm, f/2.55 to 3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.27  # no value depends on it

POSITIONS = {  # d6, d13, d17
    1: (15.531, 1.0, 2.038403),
    2: (7.207, 3.334, 2.043049),
    3: (1.5, 6.995, 1.99964),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 0.00017978, -3.0828e-07, 7.1904e-08),
    12: (0.0, -0.0018066, -5.4257e-05, -7.6508e-06),
    15: (0.0, 0.00029756, -6.2953e-06, -7.7785e-08),
}  # fmt: skip


def rows(d6, d13, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (64.355, 0.65, 1.48749),  # 1
        (9.616, 1.136, None),
        (15.072, 1.4, 1.5251),
        (6.352, 1.939, None),
        (8.584, 2.06, 1.84877),  # 5
        (12.547, d6, None),
        (0.0, 1.5, None),
        (5.666, 3.346, 1.7545),
        (-8.847, 0.1, None),
        (-7.39, 0.6, 1.5834),  # 10
        (4.818, 0.4, None),
        (6.048, 2.459, 1.5251),
        (9.906, d13, None),
        (11.941, 1.979, 1.5251),
        (-29.235, 0.5, None),  # 15
        (0.0, 3.4, 1.54426),
        (0.0, d17, None),  # 17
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
