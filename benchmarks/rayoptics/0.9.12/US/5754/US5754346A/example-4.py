"""Zoom lens, 10 elements, 1 to 12.42 mm, f/1.85 to 2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d12, d15, d22
    1: (0.17, 4.46, 1.9, 0.9189),
    2: (3.37, 0.53, 0.91, 2.639854),
    3: (4.74, 0.26, 1.57, 0.885477),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (8.95243e-09, -0.0068774, -0.000587727, -2.90151e-05, -5.62248e-06),
}  # fmt: skip


def rows(d6, d12, d15, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (12.706, 0.26, 1.84666),  # 1
        (5.714, 0.32, None),
        (9.95, 0.74, 1.6968),
        (-132.678, 0.04, None),
        (4.723, 0.98, 1.6968),  # 5
        (91.165, d6, None),
        (12.228, 0.17, 1.7725),
        (1.477, 0.57, None),
        (-3.491, 0.15, 1.72),
        (2.001, 0.22, None),  # 10
        (2.48, 0.52, 1.84666),
        (15.996, d12, None),
        (0.0, 0.33, None),
        (5.325, 0.76, 1.58313),
        (-6.105, d15, None),  # 15
        (3.998, 0.17, 1.84666),
        (1.916, 0.74, 1.51633),
        (-6.045, 0.22, None),
        (-614.015, 0.41, 1.51633),
        (-4.554, 1.09, None),  # 20
        (0.0, 1.09, 1.51633),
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
