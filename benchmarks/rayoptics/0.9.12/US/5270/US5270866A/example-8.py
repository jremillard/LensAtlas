"""Zoom lens, 8 elements, 36.5 to 97.3 mm, f/3.4 to 7.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d13, d17
    1: (16.07, 13.11, 10.67198),
    2: (1.05, 8.37, 31.838),
    3: (0.69, 2.45, 58.21378),
}

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10
    3: (0.0, 3.063e-05, -7.446e-06, -2.976e-08, 7.224e-11, -3.603e-13),
    16: (0.0, -0.03597, -6.077e-05, -7.158e-08, -8.399e-10, -5.079e-12),
}  # fmt: skip


def rows(d4, d13, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (-88.79, 1.95, 1.72),  # 1
        (27.82, 0.58, None),
        (21.34, 3.58, 1.68893),
        (45.98, d4, None),
        (33.1, 3.36, 1.57135),  # 5
        (-59.4, 0.59, None),
        (16.68, 3.06, 1.57135),
        (98.52, 0.72, None),
        (-53.22, 4.33, 1.84666),
        (19.17, 0.72, None),  # 10
        (41.1, 3.69, 1.68893),
        (-27.53, 1.59, None),
        (0.0, d13, None),
        (-34.08, 3.96, 1.68893),
        (-15.52, 2.75, None),  # 15
        (-58.6, 1.69, 1.66672),
        (-94.33, d17, None),  # 17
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
                coefs=[*terms],  # starts with r^2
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
