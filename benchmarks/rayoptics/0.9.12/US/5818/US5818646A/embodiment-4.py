"""Zoom lens, embodiment 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d11, d14, d18, d22
    1: (0.17, 2.46, 0.75, 0.17, 0.7794769),
    2: (1.59, 1.04, 0.41, 0.52, 0.7733845),
    3: (2.53, 0.1, 0.76, 0.17, 0.8008923),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (-1.27736, 0.00921876, 0.00100869, 0.0),
    17: (0.0428007, -0.0240038, 0.0108291, 0.0),
    18: (-35.7091, -0.00156404, 0.0645822, 0.0),
    20: (-62.8598, 0.176148, -0.128981, -0.122038),
}  # fmt: skip


def rows(d5, d11, d14, d18, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (12.939, 0.17, 1.846659),  # 1
        (3.198, 1.12, 1.772499),
        (-34.756, 0.04, None),
        (3.098, 0.54, 1.834),
        (7.669, d5, None),  # 5
        (7.434, 0.12, 1.77249),
        (0.938, 0.41, None),
        (-1.654, 0.12, 1.696797),
        (2.011, 0.21, None),
        (2.401, 0.28, 1.846659),  # 10
        (18.973, d11, None),
        (1.54, 0.54, 1.583126),
        (106.655, 0.17, None),
        (0.0, d14, None),
        (1.628, 0.12, 1.922862),  # 15
        (0.949, 0.0, None),
        (0.958, 0.76, 1.6691),
        (-3.722, d18, None),
        (-4.758, 0.12, 1.6691),
        (3.071, 0.18, None),  # 20
        (0.0, 0.85, 1.51633),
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
