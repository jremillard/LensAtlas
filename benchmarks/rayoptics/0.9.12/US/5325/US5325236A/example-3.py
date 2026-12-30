"""Zoom lens, 14 elements, 16 to 21.19 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 0.8  # no value depends on it

POSITIONS = {  # d4, d11, d25
    1: (1.0, 10.5, 42.40255),
    2: (2.77, 4.63, 46.49949),
    3: (3.0, 0.3, 50.59899),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.18772e-05, -6.47961e-10, -9.03683e-12, 1.90819e-14),
    23: (0.0, 1.00309e-05, 5.01593e-09, 3.07479e-10, 2.97895e-13),
}  # fmt: skip


def rows(d4, d11, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (54.552, 3.1, 1.6968),  # 1
        (26.75, 10.78, None),
        (82.495, 8.08, 1.60311),
        (127.24, d4, None),
        (68.251, 1.3, 1.6968),  # 5
        (16.227, 10.58, None),
        (-55.389, 1.9, 1.6968),
        (39.316, 4.58, 1.64769),
        (-234.308, 0.2, None),
        (34.477, 1.92, 1.7725),  # 10
        (56.139, d11, None),
        (39.553, 9.53, 1.56732),
        (-12.847, 2.06, 1.804),
        (-16.882, 1.57, None),
        (-14.071, 0.9, 1.804),  # 15
        (-34.056, 0.9, None),
        (0.0, 0.9, None),
        (62.516, 9.52, 1.65426),
        (-8.425, 2.1, 1.64769),
        (234.408, 0.74, None),  # 20
        (-72.124, 0.67, 1.84666),
        (26.741, 5.17, 1.51633),
        (-15.383, 0.1, None),
        (133.778, 2.72, 1.7725),
        (-158.302, d25, None),  # 25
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
