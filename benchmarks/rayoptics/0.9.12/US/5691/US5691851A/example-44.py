"""Zoom lens, 13 elements, 29 to 100.99 mm, f/3.13 to 8.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9, d12, d18, d24
    1: (9.5, 1.8, 3.21, 10.43, 7.904382),
    2: (5.85, 4.9, 2.26, 4.5, 25.95096),
    3: (0.86, 8.02, 0.63, 1.09, 57.59097),
}

ASPHERES = {  # surface: K, A4, A6
    15: (-11.05, 8.344e-06, 3.774e-08),
}  # fmt: skip


def rows(d4, d9, d12, d18, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (-92.61, 1.3, 1.77249),  # 1
        (22.41, 3.19, None),
        (28.98, 2.5, 1.80518),
        (82.62, d4, None),
        (42.9, 1.0, 1.80518),  # 5
        (17.61, 3.1, 1.48749),
        (-224.38, 0.2, None),
        (21.69, 3.0, 1.58312),
        (-60.66, d9, None),
        (-22.32, 1.0, 1.71999),  # 10
        (27.66, 2.5, 1.68893),
        (-54.13, d12, None),
        (0.0, 1.1, None),
        (308.85, 1.8, 1.80518),
        (-50.98, 0.12, None),  # 15
        (91.64, 1.1, 1.84665),
        (20.47, 3.9, 1.48749),
        (-19.97, d18, None),
        (-69.49, 2.2, 1.84665),
        (-33.75, 2.27, None),  # 20
        (-43.23, 1.5, 1.77249),
        (473.67, 4.0, None),
        (-16.98, 1.5, 1.77249),
        (-248.23, d24, None),  # 24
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
