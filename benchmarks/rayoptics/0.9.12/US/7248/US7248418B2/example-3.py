"""Zoom lens, 9 elements, 5.64 to 16.8 mm, f/2.13 to 5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.28  # no value depends on it

POSITIONS = {  # d4, d7, d15, d19, d21
    1: (1.5, 12.31, 3.17, 0.7, 0.602537),
    2: (6.6, 2.71, 1.4, 6.97, 0.613449),
    3: (4.01, 0.8, 0.88, 12.0, 0.576146),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (14.9021, -0.00374979, -0.000223417, 1.27559e-05, -3.03564e-06),
    15: (0.294165, 0.000467205, -0.000133565, 1.28139e-05, -1.54544e-06),
    16: (-4707610.0, 0.00690793, -0.000309883, 9.86846e-05, -1.24701e-06),
    17: (-3933610.0, 0.0054911, -0.000123267, -1.25373e-06, 2.4677e-05),
}  # fmt: skip


def rows(d4, d7, d15, d19, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (26.248, 0.8, 1.696797),  # 1
        (11.139, 2.5, None),
        (0.0, 10.0, 1.696797),
        (0.0, d4, None),
        (-34.597, 0.7, 1.603112),  # 5
        (43.046, 1.4, 1.805181),
        (-140.373, d7, None),
        (0.0, 0.7, None),
        (5.194, 2.0, 1.48749),
        (-164.837, 0.25, None),  # 10
        (-14.903, 1.7, 1.666718),
        (-4.462, 0.6, 1.834),
        (-64.758, 0.2, None),
        (13.569, 2.0, 1.48749),
        (-5.014, d15, None),  # 15
        (88.288, 1.2, 1.49171),
        (67.332, 1.0, None),
        (-3.408, 0.7, 1.729157),
        (-12.646, d19, None),
        (0.0, 0.6, 1.51633),  # 20
        (0.0, d21, None),  # 21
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
