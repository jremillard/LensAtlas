"""Zoom lens, 14 elements, 3.897 to 93.597 mm, f/1.63 to 3.53. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.19  # no value depends on it

POSITIONS = {  # d7, d14, d15, d22, d25
    1: (0.9, 55.014, 14.003, 3.845, 1.736),
    2: (33.753, 22.161, 3.501, 8.819, 7.263),
    3: (52.914, 3.0, 3.5, 8.438, 7.645),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, 7.71572e-06, 8.73036e-08, -7.87975e-10, 2.1081e-12),
    9: (0.0, 1.50175e-06, 2.96872e-08, -8.68167e-11, -2.72825e-12),
    12: (0.0, 4.90915e-06, -3.93344e-07, 4.38909e-09, -2.06132e-11),
    16: (0.0, -3.53108e-05, 5.39872e-07, -9.18933e-09, 2.65872e-11),
    17: (0.0, -2.66568e-05, 8.1034e-07, -1.3684e-08, 5.59271e-11),
    20: (0.0, -3.40332e-05, 8.72643e-08, -1.62873e-09, 3.8126e-12),
    23: (0.0, -4.21907e-06, 1.93764e-07, -4.33975e-09, 3.50556e-11),
}  # fmt: skip


def rows(d7, d14, d15, d22, d25):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (205.974, 1.6, 1.90366),  # 1
        (62.082, 9.514, 1.497),
        (-753.562, 0.15, None),
        (64.365, 7.151, 1.59282),
        (728.586, 0.15, None),  # 5
        (68.285, 3.863, 1.8042),
        (142.916, d7, None),
        (150.0, 1.2, 1.88202),
        (12.454, 7.384, None),
        (-16.84, 0.6, 1.881),  # 10
        (-1526.825, 0.5, None),
        (81.09, 3.695, 1.92286),
        (-20.423, 0.6, 1.7725),
        (-87.816, d14, None),
        (0.0, d15, None),  # 15
        (14.63, 2.747, 1.68893),
        (31.156, 6.22, None),
        (34.396, 0.5, 1.92119),
        (15.679, 1.5, None),
        (19.209, 3.983, 1.4971),  # 20
        (-22.605, 0.5, 1.71736),
        (-35.497, d22, None),
        (22.049, 3.751, 1.4971),
        (-19.111, 0.5, 1.58144),
        (-57.146, d25, None),  # 25
        (0.0, 2.345, 1.5168),
        (0.0, 1.0, None),
        (0.0, 17.2, 1.5168),
        (0.0, 0.53, None),  # 29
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
