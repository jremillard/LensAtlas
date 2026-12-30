"""Zoom lens, 11 elements, 1 to 12.65 mm, f/1.8 to 1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d12, d15, d25
    1: (0.17, 6.38, 2.54, 0.8638421),
    2: (3.8, 1.96, 2.49, 1.704538),
    3: (6.22, 0.33, 2.54, 0.8763951),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (0.00361, -0.001746, 4.681e-05, 4.104e-05, -3.32e-05),
}  # fmt: skip


def rows(d6, d12, d15, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (25.907, 0.391, 1.84666),  # 1
        (8.416, 0.312, None),
        (12.008, 1.13, 1.6968),
        (-45.235, 0.043, None),
        (6.531, 1.195, 1.6968),  # 5
        (73.064, d6, None),
        (8.118, 0.173, 1.883),
        (1.73, 0.861, None),
        (-2.748, 0.152, 1.6968),
        (3.014, 0.217, None),  # 10
        (3.614, 0.434, 1.84666),
        (-11.227, d12, None),
        (0.0, 1.413, None),
        (5.282, 0.434, 1.60311),
        (15.536, d15, None),  # 15
        (-5.179, 0.434, 1.51742),
        (-4.751, 0.032, None),
        (6.988, 0.195, 1.80518),
        (3.039, 0.76, 1.48749),
        (-5.586, 0.032, None),  # 20
        (3.239, 0.543, 1.48749),
        (13.677, 0.869, None),
        (0.0, 0.543, 1.51633),
        (0.0, 3.26, 1.60342),
        (0.0, d25, None),  # 25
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
