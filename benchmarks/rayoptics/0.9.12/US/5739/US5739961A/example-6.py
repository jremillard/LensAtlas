"""Zoom lens, 11 elements, 1 to 12.39 mm, f/1.65 to 2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d12, d17, d24
    1: (0.17, 4.68, 1.51, 0.9448606),
    2: (3.38, 0.55, 0.74, 2.633138),
    3: (4.75, 0.26, 1.38, 0.9091906),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (1.02e-08, -0.0027345, 0.000223193, 0.000446818, 6.6946e-05),
}  # fmt: skip


def rows(d6, d12, d17, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (14.22, 0.26, 1.84666),  # 1
        (6.045, 0.27, None),
        (10.123, 0.74, 1.6968),
        (-72.25, 0.04, None),
        (4.844, 1.09, 1.6968),  # 5
        (79.5, d6, None),
        (21.018, 0.17, 1.7725),
        (1.334, 0.57, None),
        (-3.14, 0.15, 1.6968),
        (2.889, 0.22, None),  # 10
        (3.03, 0.52, 1.84666),
        (110.019, d12, None),
        (0.0, 0.33, None),
        (5.121, 0.76, 1.58313),
        (-2.891, 0.1, None),  # 15
        (-2.247, 0.22, 1.60342),
        (-3.77, d17, None),
        (4.783, 0.17, 1.84666),
        (2.014, 0.76, 1.51823),
        (-4.742, 0.22, None),  # 20
        (64.162, 0.41, 1.51823),
        (-6.0, 1.09, None),
        (0.0, 1.09, 1.51633),
        (0.0, d24, None),  # 24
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
