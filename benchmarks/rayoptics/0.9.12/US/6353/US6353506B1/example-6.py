"""Zoom lens, 14 elements, 7.43 to 21.33 mm, f/2.7 to 3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.37  # no value depends on it

POSITIONS = {  # d5, d11, d12, d18, d23, d25
    1: (1.4, 12.8, 5.498, 4.552, 1.0, 3.225751),
    2: (7.25, 6.95, 3.155, 6.895, 1.0, 3.209785),
    3: (13.1, 1.1, 1.335, 8.715, 1.0, 3.191829),
    4: (1.4, 12.8, 5.498, 4.212, 1.34, 3.227663),
    5: (7.25, 6.95, 3.155, 6.028, 1.867, 3.215408),
    6: (13.1, 1.1, 1.335, 6.522, 3.193, 3.20699),
    7: (4.05, 10.15, 2.08, 8.126, 0.844, 3.21092),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 8.7633e-05, -1.00557e-06, 8.70046e-09, -4.6538e-11),
    13: (-4.77319, 0.00012939, -1.3066e-07, -1.21202e-07, 3.2395e-09),
    23: (3.43729, 0.00027881, -1.81528e-06, 3.16416e-08, -4.87685e-10),
}  # fmt: skip


def rows(d5, d11, d12, d18, d23, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (123.0, 1.4, 1.84666),  # 1
        (39.977, 2.6, 1.7725),
        (0.0, 0.1, None),
        (22.002, 2.33, 1.7725),
        (49.5, d5, None),  # 5
        (1000.0, 0.03, 1.50703),
        (162.601, 0.97, 1.8061),
        (6.689, 2.87, None),
        (-17.299, 0.8, 1.60311),
        (8.203, 4.12, 1.834),  # 10
        (-28.59, d11, None),
        (0.0, d12, None),
        (12.249, 0.03, 1.50703),
        (13.21, 4.44, 1.58913),
        (-19.759, 0.1, None),  # 15
        (12.15, 3.06, 1.7725),
        (-47.804, 0.8, 1.80518),
        (7.2, d18, None),
        (-22.913, 1.0, 1.62004),
        (-273.27, 0.1, None),  # 20
        (14.061, 3.34, 1.7433),
        (-36.932, 0.1, 1.50703),
        (-25.189, d23, None),
        (0.0, 3.332, 1.5168),
        (0.0, d25, None),  # 25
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
table = rows(*POSITIONS[6])
lens = build(table)
out["f_6"] = focal_length(lens)
table = rows(*POSITIONS[7])
lens = build(table)
out["f_7"] = focal_length(lens)
print(json.dumps(out))
