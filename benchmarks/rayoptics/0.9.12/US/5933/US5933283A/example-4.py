"""Zoom lens, 10 elements, 1 to 10 mm, f/1.84 to 2.64. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d15, d20
    1: (0.17, 2.45, 1.48, 0.794607),
    2: (2.01, 0.62, 0.55, 1.736594),
    3: (2.53, 0.1, 1.48, 0.809781),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (-1.543, 0.01372, -0.001849, 0.009079, -0.00299),
    12: (-9.27, -0.001172, 0.007837, 0.0, 0.0),
    16: (-0.04313, -0.01153, 0.00898, -0.003936, -0.009666),
}  # fmt: skip


def rows(d5, d10, d15, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (11.98, 0.17, 1.92286),  # 1
        (4.18, 1.1, 1.78589),
        (-19.421, 0.04, None),
        (3.0, 0.55, 1.77249),
        (6.278, d5, None),  # 5
        (5.431, 0.12, 1.88299),
        (0.949, 0.49, None),
        (-1.178, 0.12, 1.66671),
        (1.518, 0.42, 1.84665),
        (-10.463, d10, None),  # 10
        (1.419, 0.61, 1.58312),
        (-4.395, 0.17, None),
        (0.0, 0.19, None),
        (1.638, 0.12, 1.92286),
        (1.107, d15, None),  # 15
        (1.981, 0.54, 1.58312),
        (-1.745, 0.12, 1.84665),
        (-3.575, 0.18, None),
        (0.0, 0.8, 1.51633),
        (0.0, d20, None),  # 20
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
