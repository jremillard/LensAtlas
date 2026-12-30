"""Zoom lens, 4 elements, 6.004 to 17.94 mm, f/3.04 to 5.23. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.3  # no value depends on it

POSITIONS = {  # d4, d9
    1: (13.2974, 9.4288),
    2: (4.5198, 14.4655),
    3: (1.6, 19.5101),
}

ASPHERES = {  # surface: K, A4, A6
    1: (0.0, 0.0001459, 0.0),
    2: (0.0, -0.00065163, 4.4567e-05),
    3: (0.0, -0.00089735, 4.6463e-05),
    4: (0.0, -0.00061437, 3.0689e-05),
    6: (0.0, -0.00020881, 0.0),
    7: (0.0, 0.0037741, 0.0),
    8: (0.0, 0.011838, -0.00014228),
    9: (0.0, 0.0073941, 0.00010081),
}  # fmt: skip


def rows(d4, d9):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (-48.0, 1.0, 1.7432),  # 1
        (5.6908, 1.4977, None),
        (7.4496, 1.5669, 1.84666),
        (12.8049, d4, None),
        (0.0, -0.5, None),  # 5
        (4.7641, 2.3639, 1.497),
        (-7.9339, 0.8763, None),
        (-4.2374, 1.0952, 1.84666),
        (-6.5441, d9, None),
        (0.0, 0.96, 1.54771),  # 10
        (0.0, 0.6, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.5, None),  # 13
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
