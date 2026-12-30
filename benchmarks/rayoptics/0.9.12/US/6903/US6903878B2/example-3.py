"""Zoom lens, 8 elements, 1 to 2 mm, f/2.83 to 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d7, d13, d15, d17
    1: (1.12, 0.63, 0.98, 0.41, 0.1546568),
    2: (0.48, 0.34, 1.51, 0.48, 0.1582442),
    3: (0.32, 0.02, 2.09, 0.57, 0.1414719),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -0.152672, -0.0234195, -0.174716, -0.170037),
    8: (0.0, -0.106474, -0.100932, 0.0, 0.0),
    14: (0.0, -0.0719291, 0.0565792, -0.0816574, 0.025109),
}  # fmt: skip


def rows(d6, d7, d13, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (7.626, 0.21, 1.6747),  # 1
        (0.889, 0.19, None),
        (3.001, 0.1, 1.72825),
        (1.283, 0.16, None),
        (1.459, 0.24, 1.84666),  # 5
        (5.162, d6, None),
        (0.0, d7, None),
        (0.919, 0.38, 1.6935),
        (-2.044, 0.08, 1.517417),
        (0.774, 0.22, None),  # 10
        (3.028, 0.08, 1.84666),
        (0.901, 0.35, 1.772499),
        (-4.89, d13, None),
        (2.376, 0.25, 1.58313),
        (-29.221, d15, None),  # 15
        (0.0, 0.48, 1.51633),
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
