"""Zoom lens, 10 elements, 1 to 9.9 mm, f/1.6 to 2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d11, d16, d20, d22
    1: (0.14, 3.5, 1.17, 1.77, 0.2815843),
    2: (2.19, 1.45, 0.51, 2.43, 0.2808425),
    3: (3.39, 0.25, 1.17, 1.77, 0.2808223),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    20: (-3.4331, -0.0067152, -0.0035262, 0.00044575, -0.001819),
}  # fmt: skip


def rows(d5, d11, d16, d20, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (6.5907, 0.2301, 1.84666),  # 1
        (3.9488, 0.9204, 1.51633),
        (-198.5269, 0.0354, None),
        (3.9297, 0.531, 1.6968),
        (13.9472, d5, None),  # 5
        (4.8395, 0.1239, 1.7725),
        (1.1285, 0.5398, None),
        (-1.8261, 0.1239, 1.6968),
        (2.6615, 0.1947, None),
        (3.0356, 0.3009, 1.84666),  # 10
        (-41.727, d11, None),
        (0.0, 0.1947, None),
        (4.3484, 0.5664, 1.6968),
        (-4.7176, 0.6823, None),
        (-2.0171, 0.177, 1.78472),  # 15
        (-3.062, d16, None),
        (2.739, 0.1239, 1.84666),
        (1.6136, 0.0492, None),
        (1.7763, 0.9735, 1.58313),
        (-2.7965, d20, None),  # 20
        (0.0, 0.885, 1.51633),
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
