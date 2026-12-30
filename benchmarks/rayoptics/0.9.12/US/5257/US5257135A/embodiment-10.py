"""Zoom lens, 8 elements, 28.8 to 82.5 mm, f/4.1 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d11, d12, d16
    1: (2.0, 6.646, 7.0, 40.62118),
    2: (19.033, 3.972, 4.0, 49.79727),
    3: (34.671, 3.0, 1.0, 57.27036),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, -2.1123e-05, 0.0, 0.0, 0.0, 0.0),
    8: (0.0, -7.498e-06, -4.6684e-07, -9.9534e-10, 1.2148e-11, 1.398e-13),
    9: (0.0, 1.3222e-06, 7.5786e-09, 4.5692e-11, 1.9353e-13, 7.8471e-16),
    10: (0.0, 3.2493e-05, 9.49e-08, 6.7364e-10, 5.8229e-13, -4.2438e-14),
    11: (0.0, -2.8703e-05, -2.0502e-07, -1.7964e-09, -4.1216e-12, 3.6848e-14),
    13: (0.0, -3.2731e-05, -1.9731e-07, -9.5636e-10, -9.98e-12, -7.1499e-14),
    14: (0.0, 3.234e-05, 6.6706e-08, -1.7053e-09, -3.4175e-11, -2.9365e-13),
    15: (0.0, -4.6422e-05, -1.9787e-07, -4.9944e-09, -1.3816e-11, 7.5508e-14),
}  # fmt: skip


def rows(d5, d11, d12, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (75.303, 1.7, 1.84666),  # 1
        (51.0, 10.0, 1.67),
        (433.124, 0.1, None),
        (34.647, 4.0, 1.7725),
        (37.036, d5, None),  # 5
        (23.933, 2.5, 1.7725),
        (10.249, 7.0, None),
        (-764.965, 2.0, 1.7725),
        (17.142, 1.571, None),
        (27.933, 2.0, 1.80518),  # 10
        (261.492, d11, None),
        (0.0, d12, None),
        (13.67, 8.0, 1.4931),
        (-19.825, 1.0, None),
        (34.896, 2.868, 1.84666),  # 15
        (18.585, d16, None),  # 16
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
