"""Zoom lens, 11 elements, 36.2 to 101.3 mm, f/4.65 to 6.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d16, d22
    1: (1.8, 11.106, 6.986371),
    2: (10.916, 5.105, 21.361304),
    3: (14.914, 0.8, 47.251217),
}

ASPHERES = {  # surface: K, A4, A6
    16: (-2.1531, -8.2929e-05, 1.1896e-07),
    20: (-1.5014, -4.697e-05, -2.7569e-08),
}  # fmt: skip


def rows(d6, d16, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (30.5186, 1.0, 1.85026),  # 1
        (15.8804, 0.2, None),
        (15.6426, 3.0, 1.6516),
        (33.7688, 0.15, None),
        (16.0462, 2.6, 1.60311),  # 5
        (29.9798, d6, None),
        (-14.6206, 0.8, 1.7725),
        (37.2143, 0.4, None),
        (40.1418, 2.2, 1.84666),
        (-19.4293, 1.0, None),  # 10
        (0.0, 1.0, None),
        (28.6091, 2.2, 1.60311),
        (-38.1434, 0.55, None),
        (-17.2396, 0.8, 1.78472),
        (18.9517, 2.8, 1.60311),  # 15
        (-11.9431, d16, None),
        (-20.3877, 1.0, 1.7725),
        (-1114.6669, 0.15, None),
        (212.9899, 4.8, 1.80518),
        (-26.4438, 2.763, None),  # 20
        (-17.8873, 1.2, 1.7725),
        (1429.9313, d22, None),  # 22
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
