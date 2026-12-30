"""Zoom lens, 7 elements, 7.73 to 19.64 mm, f/2.75 to 4.09. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.39  # no value depends on it

POSITIONS = {  # d4, d6, d7, d13, d20
    1: (0.763, 9.097, 5.427, 0.5, 0.999861),
    2: (5.618, 4.241, 3.496, 2.432, 0.999748),
    3: (9.06, 0.8, 0.7, 5.227, 0.999789),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, -0.00065095, -1.6721e-05, -1.1123e-06),
    12: (0.0, -0.00094384, -0.00010989, 0.0),
}  # fmt: skip


def rows(d4, d6, d7, d13, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (12.7093, 0.9, 1.84666),  # 1
        (12.9208, 0.9036, None),
        (201.1721, 1.7955, 1.6968),
        (-39.5354, d4, None),
        (-22.8157, 0.7913, 1.618),  # 5
        (15.5874, d6, None),
        (0.0, d7, None),
        (5.1543, 2.5022, 1.6935),
        (-22.3031, 0.9119, None),
        (32.2246, 0.7024, 1.84666),  # 10
        (4.1669, 0.6233, None),
        (4.5536, 1.4312, 1.6935),
        (5.234, d13, None),
        (8.9826, 1.7462, 1.69895),
        (369.4686, 0.4813, None),  # 15
        (0.0, 1.2, 1.51633),
        (0.0, 3.3, 1.54771),
        (0.0, 0.375, None),
        (0.0, 0.45, 1.51633),
        (0.0, d20, None),  # 20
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
