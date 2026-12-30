"""Zoom lens, 5 elements, 5.92 to 11.5 mm, f/3.58 to 5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.3  # no value depends on it

POSITIONS = {  # d4, d9, d11
    1: (6.6, 6.57, 1.23),
    2: (3.56, 8.45, 1.22),
    3: (1.3, 11.18, 1.21),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-3.202, 0.00894481, -0.000615065, 4.52314e-05, -1.53842e-06, 0.0),
    6: (-4.132, 0.00581884, -0.000401777, 5.33499e-05, -4.5842e-06, -1e-07),
    9: (0.0, 0.00474901, -8.09534e-05, 0.000132302, -8.52519e-06, 0.0),
}  # fmt: skip


def rows(d4, d9, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (27.175, 1.2, 1.8061),  # 1
        (3.327, 1.6, None),
        (6.087, 1.7, 1.84666),
        (12.927, d4, None),
        (0.0, -0.2, None),  # 5
        (4.355, 1.8, 1.7433),
        (50.0, 0.85, 1.84666),
        (5.063, 2.75, 1.51633),
        (-20.026, d9, None),
        (0.0, 1.3, 1.51633),  # 10
        (0.0, d11, None),  # 11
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
