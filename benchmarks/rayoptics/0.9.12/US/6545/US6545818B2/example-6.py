"""Zoom lens, 26 elements, 5.72 to 45.77 mm, f/1.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 29
EPD = 0.29  # no value depends on it

POSITIONS = {  # d18, d25, d28, d48
    1: (1.04, 37.87, 3.76, 8.509812),
    2: (28.92, 6.81, 6.94, 8.507293),
    3: (36.41, 2.49, 3.76, 8.51213),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, 2.20797e-07, 4.03237e-11, -1.12248e-13, 7.20739e-17),
    18: (0.0, 4.53343e-07, 1.04984e-10, -1.46159e-13, 1.14652e-16),
}  # fmt: skip


def rows(d18, d25, d28, d48):
    """Surfaces 1 to 48: radius (0 is flat), thickness, index."""
    return [
        (125.853, 2.4, 1.77621),  # 1
        (53.278, 21.45, None),
        (489.912, 2.0, 1.60548),
        (74.729, 15.49, None),
        (-283.348, 2.0, 1.62287),  # 5
        (116.147, 0.2, None),
        (93.586, 10.18, 1.81265),
        (420.585, 4.13, None),
        (-1465.234, 14.78, 1.51825),
        (-70.278, 0.2, None),  # 10
        (-297.369, 14.89, 1.48915),
        (-45.835, 2.2, 1.80642),
        (-126.754, 12.7, None),
        (87.235, 2.2, 1.81265),
        (59.71, 14.41, 1.49845),  # 15
        (-84.486, 0.2, None),
        (46.68, 7.55, 1.62287),
        (142.07, d18, None),
        (38.267, 1.0, 1.88814),
        (17.455, 5.81, None),  # 20
        (153.983, 0.8, 1.80811),
        (49.447, 5.47, None),
        (-18.171, 0.8, 1.77621),
        (43.398, 3.41, 1.93306),
        (-62.995, d25, None),  # 25
        (-26.199, 0.9, 1.77621),
        (29.282, 3.7, 1.81265),
        (-786.13, d28, None),
        (0.0, 2.3, None),
        (-369.12, 3.88, 1.53532),  # 30
        (-34.188, 0.15, None),
        (95.175, 10.11, 1.57392),
        (-22.019, 1.5, 1.88814),
        (-57.565, 14.0, None),
        (63.627, 6.2, 1.50349),  # 35
        (-241.89, 0.15, None),
        (88.509, 6.9, 1.50349),
        (-68.214, 0.15, None),
        (-172.36, 1.75, 1.88814),
        (34.188, 9.4, 1.50229),  # 40
        (-52.472, 0.15, None),
        (-261.12, 1.6, 1.83932),
        (28.109, 8.7, 1.48915),
        (-64.422, 0.15, None),
        (31.768, 5.0, 1.51356),  # 45
        (0.0, 3.27, None),
        (0.0, 55.5, 1.51825),
        (0.0, d48, None),  # 48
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
