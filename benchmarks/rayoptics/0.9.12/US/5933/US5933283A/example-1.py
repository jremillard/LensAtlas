"""Zoom lens, 10 elements, 1 to 10.01 mm, f/1.85 to 2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d15, d20
    1: (0.17, 2.48, 1.35, 0.717485),
    2: (1.63, 1.02, 0.51, 1.568183),
    3: (2.53, 0.12, 1.36, 0.739648),
}

ASPHERES = {  # surface: K, A4, A6
    11: (-1.12681, 0.00306172, -0.000926342),
    16: (-1.25939, 0.0182396, 0.00168665),
}  # fmt: skip


def rows(d5, d10, d15, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (10.168, 0.17, 1.846659),  # 1
        (3.618, 1.2, 1.696797),
        (-23.963, 0.04, None),
        (3.274, 0.64, 1.772499),
        (9.385, d5, None),  # 5
        (9.119, 0.12, 1.882997),
        (0.886, 0.47, None),
        (-1.285, 0.12, 1.603112),
        (1.367, 0.47, 1.846659),
        (-20.061, d10, None),  # 10
        (1.317, 0.66, 1.6691),
        (-9.175, 0.17, None),
        (0.0, 0.2, None),
        (1.673, 0.12, 1.922862),
        (0.975, d15, None),  # 15
        (1.587, 0.61, 1.583126),
        (-1.913, 0.12, 1.846659),
        (-4.587, 0.18, None),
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
