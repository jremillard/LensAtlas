"""Zoom lens for a video camera, 8 elements, 7 to 21 mm, f/2.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.36  # no value depends on it

POSITIONS = {  # d4, d8, d10, d22
    1: (0.763, 0.8, 11.307, 0.9995),
    2: (6.444, 1.518, 4.908, 0.9998),
    3: (11.039, 0.8, 1.032, 0.9992),
}

ASPHERES = {  # surface: K, A4, A6, A8
    14: (0.0, 0.00028577, -1.5386e-07, 2.7645e-06),
    17: (0.0, 0.00080707, 9.2142e-06, 1.0054e-06),
}  # fmt: skip


def rows(d4, d8, d10, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (17.0165, 0.9, 1.84666),  # 1
        (12.7572, 0.3767, None),
        (13.8099, 3.8143, 1.6968),
        (1844.0078, d4, None),
        (-366.6231, 0.7, 1.6968),  # 5
        (7.4382, 1.4413, None),
        (-35.1868, 0.7, 1.617),
        (13.5189, d8, None),
        (12.0015, 1.6, 1.84666),
        (40.2557, d10, None),  # 10
        (0.0, 0.8, None),
        (35.9168, 2.3, 1.72),
        (-14.3651, 0.7, None),
        (-4.5184, 0.8, 1.80518),
        (-19.8891, 0.03, None),  # 15
        (34.4258, 2.7326, 1.6935),
        (-5.3468, 10.41, None),
        (0.0, 1.2, 1.51633),
        (0.0, 3.3, 1.54771),
        (0.0, 0.375, None),  # 20
        (0.0, 0.45, 1.51633),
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
