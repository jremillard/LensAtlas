"""Zoom lens, 6 elements, 5.43 to 10.34 mm, f/2.88 to 3.87. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.27  # no value depends on it

POSITIONS = {  # d4, d9, d11, d13
    1: (9.72, 1.82, 5.5, 0.792934),
    2: (4.94, 2.69, 7.14, 0.7943525),
    3: (1.83, 3.06, 9.28, 0.7898869),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.69447, 0.00201718, -1.34866e-05, -7.72533e-07, 3.04415e-08),
    6: (0.214569, -0.00100681, -4.46865e-05, -7.87034e-06, -3.05187e-07),
    9: (0.0, 0.00304818, 0.000491291, -5.84486e-05, 7.22716e-06),
}  # fmt: skip


def rows(d4, d9, d11, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (154.287, 1.2, 1.80238),  # 1
        (3.866, 1.4, None),
        (7.306, 1.6, 1.84666),
        (28.371, d4, None),
        (0.0, 0.7, None),  # 5
        (4.025, 2.0, 1.7433),
        (-20.592, 0.2, None),
        (593.715, 0.7, 1.83243),
        (4.239, d9, None),
        (33.231, 1.4, 1.603112),  # 10
        (-10.531, d11, None),
        (0.0, 2.5, 1.51633),
        (0.0, d13, None),  # 13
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
