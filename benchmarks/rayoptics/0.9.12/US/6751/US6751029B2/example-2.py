"""Zoom lens, 13 elements, 1 to 9.5 mm, f/1.85 to 2.41. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d15, d18, d22
    1: (0.17, 3.7, 1.2, 0.7, 0.2514859),
    2: (2.81, 1.06, 0.61, 1.29, 0.2572872),
    3: (3.31, 0.56, 1.13, 0.77, 0.2714801),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    12: (-2.78551, 0.0796262, -0.00926559, -0.0073243, 0.00995008, 0.0),
    13: (-25216.4, 0.0219111, -0.004009, 0.0160193, -3.52999e-05, 0.0),
    16: (-13.7912, 0.152088, -0.0391705, -0.2285, 0.394277, -0.197608),
}  # fmt: skip


def rows(d5, d10, d15, d18, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (10.222, 0.32, 1.84666),  # 1
        (4.969, 1.79, 1.696797),
        (-70.432, 0.05, None),
        (4.232, 0.9, 1.696797),
        (10.787, d5, None),  # 5
        (9.382, 0.19, 1.882997),
        (1.216, 0.59, None),
        (-1.6, 0.19, 1.751127),
        (1.484, 0.68, 1.84666),
        (-5.975, d10, None),  # 10
        (0.0, 0.35, None),
        (1.542, 0.95, 1.583126),
        (-64.251, 0.05, None),
        (1.898, 0.21, 1.84666),
        (1.251, d15, None),  # 15
        (2.091, 0.95, 1.583126),
        (-1.61, 0.19, 1.84666),
        (-3.873, d18, None),
        (0.0, 0.62, 1.5168),
        (0.0, 0.29, 1.55232),  # 20
        (0.0, 0.19, 1.55671),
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
