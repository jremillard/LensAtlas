"""Zoom lens, 11 elements, 5.1 to 29.5 mm, f/2.1 to 2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.26  # no value depends on it

POSITIONS = {  # d5, d10, d14, d20, d22
    1: (0.5, 13.405, 4.485, 1.669, 2.555854),
    2: (7.841, 6.064, 2.327, 3.827, 2.561656),
    3: (13.405, 0.5, 0.2, 5.954, 2.574852),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, 0.00066406, -2.2116e-05, 6.3051e-07, 0.0),
    10: (0.0, 0.00030803, -8.7997e-06, -1.9583e-07, 1.96e-08),
    12: (0.0, -0.00016926, 1.2252e-05, -1.3532e-06, 4.6314e-08),
    14: (0.0, -0.00011449, 1.1354e-05, -1.1571e-06, 3.7393e-08),
    17: (0.0, 0.00043509, -4.301e-05, 2.2007e-07, 0.0),
    18: (0.0, 0.0021202, -6.4354e-07, 3.1309e-06, 0.0),
}  # fmt: skip


def rows(d5, d10, d14, d20, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (58.305, 0.8, 1.84666),  # 1
        (23.626, 3.907, 1.70986),
        (-111.097, 0.1, None),
        (16.699, 1.803, 1.71897),
        (26.234, d5, None),  # 5
        (23.84, 0.65, 1.7725),
        (6.746, 4.365, None),
        (-7.561, 0.7, 1.7725),
        (13.086, 1.508, 1.84666),
        (-23.505, d10, None),  # 10
        (0.0, 0.5, None),
        (14.624, 1.699, 1.7545),
        (-33.093, 0.6, 1.84666),
        (63.509, d14, None),
        (6.186, 4.237, 1.6735),  # 15
        (-20.662, 0.116, None),
        (-55.968, 1.0, 1.84666),
        (8.991, 1.261, None),
        (11.736, 1.326, 1.48749),
        (46.541, d20, None),  # 20
        (0.0, 3.4, 1.5168),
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
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
