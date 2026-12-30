"""Zoom lens, 4 elements, 3.6 to 10.8 mm, f/2.8 to 4.87. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.18  # no value depends on it

POSITIONS = {  # d2, d5, d7, d11
    1: (4.56, 0.39, 0.8, 0.510841),
    2: (2.24, 0.47, 3.04, 0.445883),
    3: (0.22, 0.94, 4.59, 0.408863),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.000572036, 0.000900099, -5.48955e-05),
    2: (0.0, -0.00197082, 0.000963123, 0.000139941),
    4: (-1.332, -0.00168761, -3.42873e-05, -0.00191821),
    5: (0.0, 0.0162582, -0.00671707, -0.000190345),
    7: (-0.808, 0.00689314, 0.0212931, -0.0048631),
    9: (-4.68, -0.00868046, -0.000193553, 1.87597e-05),
}  # fmt: skip


def rows(d2, d5, d7, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (-6.428, 0.5, 1.52542),  # 1
        (5.853, d2, None),
        (0.0, -0.02, None),
        (2.319, 1.31, 1.58313),
        (-3.417, d5, None),  # 5
        (13.426, 0.5, 1.60687),
        (1.748, d7, None),
        (-9.086, 1.04, 1.52542),
        (-3.678, 2.43, None),
        (0.0, 0.5, 1.51633),  # 10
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
