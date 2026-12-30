"""Zoom lens, 20 elements, 10 to 250 mm, f/1.8 to 2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 19
EPD = 0.5  # no value depends on it

POSITIONS = {  # d8, d15, d18, d38
    1: (2.48, 117.72, 8.0, 10.018219),
    2: (35.02, 82.39, 10.79, 10.019332),
    3: (69.69, 43.74, 14.77, 10.016641),
    4: (116.37, 1.73, 10.1, 10.018981),
    5: (121.55, 5.07, 1.58, 10.00835),
}

ASPHERES = {  # surface: K, A8, A10
    15: (0.0, -5.784e-12, 1.859e-14),
}  # fmt: skip


def rows(d8, d15, d18, d38):
    """Surfaces 1 to 38: radius (0 is flat), thickness, index."""
    return [
        (2410.58, 2.5, 1.81265),  # 1
        (237.1, 8.99, None),
        (-4779.95, 10.96, 1.43496),
        (-197.31, 0.15, None),
        (160.9, 14.57, 1.49845),  # 5
        (-564.41, 0.15, None),
        (108.51, 7.14, 1.69979),
        (187.46, d8, None),
        (64.67, 1.0, 1.88814),
        (28.76, 7.4, None),  # 10
        (-150.75, 0.8, 1.80811),
        (-293.88, 4.55, None),
        (-36.26, 0.8, 1.77621),
        (34.15, 6.98, 1.85501),
        (-163.75, d15, None),  # 15
        (-45.1, 0.9, 1.77621),
        (34.51, 4.75, 1.81265),
        (1631.97, d18, None),
        (0.0, 1.94, None),
        (-255.8, 4.17, 1.72794),  # 20
        (-60.57, 0.1, None),
        (82.07, 8.89, 1.48915),
        (-33.6, 1.4, 1.83932),
        (-153.09, 0.1, None),
        (59.05, 5.89, 1.48915),  # 25
        (5032.81, 19.17, None),
        (709.25, 5.24, 1.48915),
        (-76.03, 0.15, None),
        (-1979.45, 1.5, 1.83932),
        (39.25, 8.26, 1.48915),  # 30
        (-71.46, 0.15, None),
        (72.55, 7.78, 1.51314),
        (-44.13, 1.4, 1.83932),
        (-108.98, 0.15, None),
        (56.56, 4.0, 1.48915),  # 35
        (89.1, 3.4, None),
        (0.0, 55.5, 1.51825),
        (0.0, d38, None),  # 38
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
                coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^2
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
print(json.dumps(out))
