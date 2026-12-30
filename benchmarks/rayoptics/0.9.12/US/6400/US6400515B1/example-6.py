"""Zoom lens, 11 elements, 5.1 to 29.5 mm, f/2.04 to 2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.25  # no value depends on it

POSITIONS = {  # d5, d10, d14, d20, d22
    1: (0.5, 12.321, 4.868, 1.0, 2.798848),
    2: (7.378, 5.443, 2.651, 3.217, 2.808763),
    3: (12.321, 0.5, 0.2, 5.668, 2.812597),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 0.00021709, -1.8329e-06, 1.0898e-08, 0.0),
    7: (0.0, 0.00010916, 2.9366e-06, -5.5087e-08, 0.0),
    14: (0.0, 0.00030221, 9.4148e-06, -4.609e-07, 2.239e-08),
    17: (0.0, 0.00019557, -2.6628e-05, 4.2985e-07, 0.0),
    18: (0.0, 0.00096285, -1.8887e-05, 8.4935e-07, 0.0),
}  # fmt: skip


def rows(d5, d10, d14, d20, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (60.282, 1.1, 1.8335),  # 1
        (24.393, 3.953, 1.71402),
        (906.24, 0.1, None),
        (19.593, 2.514, 1.82317),
        (46.718, d5, None),  # 5
        (299.608, 1.2, 1.7725),
        (8.414, 5.893, None),
        (-7.59, 0.857, 1.7725),
        (38.99, 1.278, 1.8335),
        (-18.635, d10, None),  # 10
        (0.0, 0.5, None),
        (7.684, 2.101, 1.84902),
        (30.947, 1.0, 1.84666),
        (8.532, d14, None),
        (7.957, 3.139, 1.78283),  # 15
        (-25.917, 0.1, None),
        (525.29, 1.2, 1.84666),
        (6.887, 0.1, None),
        (6.336, 5.568, 1.5103),
        (-68.59, d20, None),  # 20
        (0.0, 3.4, 1.5168),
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
