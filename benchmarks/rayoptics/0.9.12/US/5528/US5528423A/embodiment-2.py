"""Zoom lens, 14 elements, 24.7 to 82.5 mm, f/3.6 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d21, d27
    1: (1.85, 12.178, 5.5, 36.672969),
    2: (18.567, 4.755, 1.95, 52.142768),
    3: (28.863, 0.8, 0.9, 64.64868),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 1.151031e-05, -5.002938e-08, 4.842063e-10, -2.66421e-12, 5.969501e-15),
    24: (0.0, -3.609628e-05, -7.132453e-08, 3.728757e-10, -5.798602e-12, 2.129306e-14),
}  # fmt: skip


def rows(d5, d14, d21, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (184.961, 2.0, 1.8335),  # 1
        (84.034, 5.7, 1.618),
        (-1406.193, 0.1, None),
        (43.462, 5.3, 1.6968),
        (100.922, d5, None),  # 5
        (100.922, 1.335, 1.85),
        (14.217, 5.6, None),
        (-44.479, 3.1, 1.75),
        (-17.094, 1.05, 1.7725),
        (43.698, 0.5, None),  # 10
        (32.415, 2.9, 1.75),
        (-92.672, 1.9, None),
        (-18.201, 1.1, 1.7545),
        (-26.737, d14, None),
        (0.0, 1.0, None),  # 15
        (33.66, 3.6, 1.51728),
        (-60.204, 0.12, None),
        (31.125, 5.4, 1.5168),
        (-56.466, 2.3, None),
        (-25.519, 1.3, 1.84666),  # 20
        (-160.204, d21, None),
        (47.74, 5.0, 1.5168),
        (-26.191, 4.0, None),
        (-250.0, 1.6, 1.781),
        (69.649, 2.9, None),  # 25
        (-27.027, 1.9, 1.618),
        (-23.537, d27, None),  # 27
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
