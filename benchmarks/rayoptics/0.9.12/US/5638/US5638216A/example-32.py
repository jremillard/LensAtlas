"""Zoom lens, 10 elements, 1 to 7.8 mm, f/1.86 to 2.55. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d11, d14, d18, d22
    1: (0.17, 2.26, 0.71, 0.39, 0.2207562),
    2: (1.42, 1.01, 0.37, 0.72, 0.2305163),
    3: (2.16, 0.27, 0.71, 0.38, 0.219595),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-0.284974, -0.0223352, -0.00854922, -0.0034106, 0.00309926),
    17: (-0.262806, -0.00971989, 0.017911, 0.0649206, -0.0173419),
    18: (-4.95403, -0.0242624, 0.00841309, 0.0140425, -0.121634),
}  # fmt: skip


def rows(d5, d11, d14, d18, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (6.8897, 0.1932, 1.80518),  # 1
        (2.9456, 0.8977, 1.60311),
        (-61.6571, 0.0341, None),
        (2.815, 0.5227, 1.7725),
        (9.4706, d5, None),  # 5
        (6.4358, 0.1136, 1.804),
        (1.0032, 0.3636, None),
        (-1.8795, 0.1136, 1.6968),
        (1.4444, 0.2045, None),
        (1.9168, 0.2386, 1.84666),  # 10
        (7.6532, d11, None),
        (0.0, 0.25, None),
        (1.58153, 0.6477, 1.58313),
        (-19.2196, d14, None),
        (1.9545, 0.1136, 1.84666),  # 15
        (0.9991, 0.0295, None),
        (1.05683, 0.7727, 1.60311),
        (-2.62575, d18, None),
        (-4.1195, 0.1364, 1.801),
        (12.8651, 0.5227, None),  # 20
        (0.0, 0.9091, 1.51633),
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
