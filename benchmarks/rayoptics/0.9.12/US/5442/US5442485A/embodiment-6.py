"""Zoom lens, 18 elements, 29.25 to 160.096 mm, f/4.65 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d14, d18, d24, d34, d36
    1: (1.0, 17.314, 9.106, 7.475, 0.252, 39.338507),
    2: (14.773, 10.385, 5.444, 3.992, 25.904, 39.345849),
    3: (36.45, 3.353, 1.0, 1.0, 41.567, 39.331545),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    23: (0.0, 1.0309e-06, 1.153e-08, -1.4336e-11, 1.6316e-13),
    33: (0.0, -3.4215e-05, -5.5083e-08, 5.7763e-11, -1.1671e-12),
}  # fmt: skip


def rows(d6, d14, d18, d24, d34, d36):
    """Surfaces 1 to 36: radius (0 is flat), thickness, index."""
    return [
        (161.706, 1.0, 1.84666),  # 1
        (75.5637, 0.519, None),
        (84.8417, 5.35, 1.713),
        (-545.5036, 0.1, None),
        (54.3103, 6.1712, 1.497),  # 5
        (492.3156, d6, None),
        (840.2819, 1.0, 1.863),
        (30.7368, 3.1078, None),
        (-474.2804, 1.0, 1.83481),
        (29.7177, 0.9315, None),  # 10
        (31.6929, 4.4298, 1.84666),
        (-60.3922, 0.1, None),
        (-61.0418, 1.0, 1.795),
        (60.9722, d14, None),
        (-32.9668, 1.0, 1.589),  # 15
        (37.8426, 1.9965, 1.80518),
        (452.8147, 1.0924, None),
        (0.0, d18, None),
        (34.9228, 2.9363, 1.67),
        (-237.3379, 0.1, None),  # 20
        (32.7873, 4.1566, 1.497),
        (-55.0571, 0.8266, None),
        (-32.2255, 1.0, 1.84666),
        (-517.2579, d24, None),
        (29.8393, 4.6573, 1.54072),  # 25
        (-67.6199, 0.15, None),
        (30.1278, 1.0632, 1.816),
        (16.383, 0.096, None),
        (16.6898, 3.5068, 1.497),
        (41.3767, 0.55, None),  # 30
        (45.4421, 2.0664, 1.74),
        (83.1446, 1.1298, None),
        (-5285.6386, 2.1165, 1.7432),
        (33.8261, d34, None),
        (40.7211, 3.0485, 1.497),  # 35
        (69.6646, d36, None),  # 36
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
