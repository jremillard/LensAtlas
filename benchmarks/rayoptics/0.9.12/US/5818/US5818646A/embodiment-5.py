"""Zoom lens, embodiment 5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d13, d16, d20
    1: (0.17, 2.49, 1.07, 0.17, 0.8541309),
    2: (2.04, 0.62, 0.59, 0.65, 0.8617164),
    3: (2.57, 0.1, 1.07, 0.17, 0.8392695),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (-1.446, 0.01002, -0.002497, 0.005984, -0.002711),
    16: (-88.72, -0.005452, 0.09315, -0.1741, 0.1682),
    17: (-9.867, 0.03615, -0.004941, 0.0, 0.0),
    18: (-47.52, 0.1281, 0.04215, -0.07886, 0.0),
}  # fmt: skip


def rows(d5, d10, d13, d16, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (16.23, 0.17, 1.92307),  # 1
        (4.1, 0.93, 1.78589),
        (-14.41, 0.04, None),
        (3.04, 0.47, 1.834),
        (6.49, d5, None),  # 5
        (6.32, 0.12, 1.88299),
        (1.0, 0.46, None),
        (-1.19, 0.12, 1.69679),
        (1.44, 0.43, 1.84665),
        (-8.86, d10, None),  # 10
        (1.57, 0.48, 1.58312),
        (73.17, 0.17, None),
        (0.0, d13, None),
        (1.62, 0.12, 1.92307),
        (0.97, 0.6, 1.6691),  # 15
        (-4.87, d16, None),
        (-8.83, 0.12, 1.6935),
        (3.53, 0.18, None),
        (0.0, 0.85, 1.51633),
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
