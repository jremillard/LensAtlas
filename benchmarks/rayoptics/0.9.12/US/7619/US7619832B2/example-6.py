"""Zoom lens, 6 elements, 6.4 to 10.36 mm, f/3.55 to 4.31. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.32  # no value depends on it

POSITIONS = {  # d7, d14, d16
    1: (8.44, 5.0, 2.626899),
    2: (3.01, 6.47, 2.631658),
    3: (1.0, 7.36, 2.625522),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (-0.00521824, 1.85904e-05, 0.000448315, -0.000156662, 2.29432e-05),
    10: (4.61553, 0.00188617, 1.71106e-05, 2.50225e-05, 5.38693e-06),
}  # fmt: skip


def rows(d7, d14, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (12.271, 1.0, 1.6968),  # 1
        (8.122, 3.19, None),
        (0.0, 12.0, 1.7725),
        (0.0, 0.61, None),
        (-14.128, 1.5, 1.84666),  # 5
        (-12.108, 0.7, 1.48749),
        (84.072, d7, None),
        (0.0, 0.3, None),
        (4.679, 2.2, 1.7432),
        (-17.498, 0.3, None),  # 10
        (-10.357, 1.0, 1.69895),
        (4.46, 0.2, None),
        (8.349, 2.0, 1.6968),
        (-16.887, d14, None),
        (0.0, 1.25, 1.51633),  # 15
        (0.0, d16, None),  # 16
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
