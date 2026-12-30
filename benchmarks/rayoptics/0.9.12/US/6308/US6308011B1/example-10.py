"""Zoom lens, 7 elements, 1 to 2.49 mm, f/2.53 to 4.04. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d13, d17
    1: (3.02, 0.92, 0.245518),
    2: (1.12, 2.53, 0.138011),
    3: (0.69, 3.38, 0.084298),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, -0.0438413, 0.00571643, -0.0322625, 0.0191194, -0.00699028),
    13: (0.0, 0.0353749, 0.0152097, -0.0284025, -0.0344719, -0.000929317),
    14: (0.0, -0.0058007, -0.00476824, 0.0113959, -0.00715811, 0.0),
}  # fmt: skip


def rows(d6, d13, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (4.9611, 0.2729, 1.6779),  # 1
        (1.4241, 0.4217, None),
        (5.5014, 0.1488, 1.7725),
        (1.4666, 0.3324, None),
        (1.9844, 0.4465, 1.84666),  # 5
        (4.9611, d6, None),
        (0.0, 0.0992, None),
        (1.227, 0.4217, 1.834),
        (7.9693, 0.058, None),
        (-4.8969, 0.3969, 1.80518),  # 10
        (1.0982, 0.0509, None),
        (1.6085, 0.3721, 1.6935),
        (-2.9553, d13, None),
        (3.0851, 0.3721, 1.58313),
        (-24.8055, 0.4961, None),  # 15
        (0.0, 0.8682, 1.51633),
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
