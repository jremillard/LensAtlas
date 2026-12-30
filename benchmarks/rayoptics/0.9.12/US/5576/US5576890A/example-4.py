"""Zoom lens, 17 elements, 28.8 to 77.49 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d14, d20, d30
    1: (48.37, 1.82, 10.45, 47.539755),
    2: (14.88, 11.82, 6.0, 52.344378),
    3: (2.28, 21.82, 1.56, 57.142388),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, -1.67796e-07, -1.68935e-09, -1.43301e-12),
}  # fmt: skip


def rows(d8, d14, d20, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (90.226, 2.0, 1.7725),  # 1
        (38.296, 9.0, None),
        (-461.888, 4.5, 1.69895),
        (-96.235, 0.12, None),
        (-179.098, 1.8, 1.7725),  # 5
        (59.711, 1.7, None),
        (39.696, 2.9, 1.84666),
        (48.254, d8, None),
        (61.886, 1.5, 1.84666),
        (36.536, 7.0, 1.713),  # 10
        (-92.015, 0.1, None),
        (43.139, 5.5, 1.7725),
        (-469.393, 1.5, 1.84666),
        (129.333, d14, None),
        (0.0, 1.0, None),  # 15
        (805.385, 4.1, 1.84666),
        (-23.912, 1.1, 1.7725),
        (56.787, 2.8, None),
        (-32.304, 1.1, 1.83481),
        (-279.112, d20, None),  # 20
        (-61.974, 1.2, 1.84666),
        (82.543, 3.8, 1.713),
        (-34.909, 0.1, None),
        (49.546, 1.8, 1.76182),
        (39.572, 3.5, None),  # 25
        (-706.308, 2.8, 1.6968),
        (-64.519, 0.1, None),
        (77.104, 4.8, 1.713),
        (-104.361, 1.4, 1.84666),
        (-193.661, d30, None),  # 30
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
