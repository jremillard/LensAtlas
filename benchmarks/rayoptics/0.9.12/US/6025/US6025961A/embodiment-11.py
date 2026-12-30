"""Zoom lens, 7 elements, 7.2 to 20.6 mm, f/3.9 to 5.77. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.36  # no value depends on it

POSITIONS = {  # d6, d15, d17
    1: (23.556, 3.0, 8.623945),
    2: (10.051, 8.049, 8.623496),
    3: (2.056, 16.575, 8.623096),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (0.0, -4.9472e-05, -9.0109e-06, 6.5226e-07, -1.4834e-08, 5.6213e-11),
    6: (0.0, -0.00020585, -1.3606e-05, 1.0689e-06, -3.4439e-08, 3.4185e-10),
}  # fmt: skip


def rows(d6, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (13.925, 1.0, 1.781),  # 1
        (8.252, 3.36, None),
        (24.43, 1.0, 1.7725),
        (8.084, 1.96, None),
        (17.271, 2.59, 1.84506),  # 5
        (49.411, d6, None),
        (0.0, 1.5, None),
        (21.471, 2.0, 1.51823),
        (-28.121, 0.2, None),
        (8.645, 1.98, 1.744),  # 10
        (24.15, 1.26, None),
        (-62.29, 2.86, 1.84666),
        (7.081, 1.75, None),
        (15.05, 2.44, 1.58144),
        (-12.512, d15, None),  # 15
        (0.0, 4.0, 1.5168),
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
