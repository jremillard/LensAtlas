"""Zoom lens, 10 elements, 1 to 9.9 mm, f/1.6 to 2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d11, d16, d21
    1: (0.15, 3.5, 1.27, 0.9885751),
    2: (2.2, 1.45, 0.59, 1.678911),
    3: (3.41, 0.25, 1.27, 0.9790098),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    19: (-3.31056, 0.00102851, -0.00189186, -0.000409005, -0.000136302),
}  # fmt: skip


def rows(d5, d11, d16, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (7.3785, 0.2301, 1.84666),  # 1
        (4.0961, 0.885, 1.51633),
        (-45.483, 0.0354, None),
        (3.7684, 0.531, 1.6968),
        (12.943, d5, None),  # 5
        (6.7097, 0.1239, 1.7725),
        (1.0902, 0.5151, None),
        (-1.8321, 0.1239, 1.6968),
        (3.2507, 0.1947, None),
        (3.3097, 0.3009, 1.84666),  # 10
        (-17.7829, d11, None),
        (0.0, 0.1947, None),
        (4.5583, 0.5664, 1.6968),
        (-4.6963, 0.5284, None),
        (-2.2258, 0.177, 1.68893),  # 15
        (-3.6822, d16, None),
        (2.842, 0.1239, 1.84666),
        (1.53, 0.9735, 1.58313),
        (-3.14, 1.1504, None),
        (0.0, 0.885, 1.51633),  # 20
        (0.0, d21, None),  # 21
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
