"""Zoom lens, embodiment 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d13, d16, d20
    1: (0.18, 2.61, 1.04, 0.2, 0.885863),
    2: (2.1, 0.69, 0.57, 0.66, 0.9017229),
    3: (2.64, 0.15, 1.04, 0.2, 0.908278),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (-1.45427, 0.00891569, -0.00415132, 0.00713161, -0.00344434),
    16: (-89.8929, -0.0202245, 0.0971386, -0.170265, 0.140666),
    17: (-80.5849, 0.0551375, 0.0295819, 0.0, 0.0),
    18: (-46.0478, 0.159286, 0.0672773, -0.0181626, 0.0),
}  # fmt: skip


def rows(d5, d10, d13, d16, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (18.69, 0.17, 1.922862),  # 1
        (4.029, 0.96, 1.804),
        (-14.339, 0.04, None),
        (3.086, 0.47, 1.834),
        (6.498, d5, None),  # 5
        (5.981, 0.12, 1.882997),
        (1.016, 0.46, None),
        (-1.218, 0.12, 1.719995),
        (1.422, 0.46, 1.846659),
        (-7.075, d10, None),  # 10
        (1.644, 0.48, 1.583126),
        (73.171, 0.24, None),
        (0.0, d13, None),
        (1.627, 0.12, 1.922862),
        (0.947, 0.6, 1.6691),  # 15
        (-4.871, d16, None),
        (-9.1, 0.12, 1.693501),
        (3.575, 0.18, None),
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
