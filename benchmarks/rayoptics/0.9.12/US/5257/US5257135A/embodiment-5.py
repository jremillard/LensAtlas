"""Zoom lens, 7 elements, 36 to 78 mm, f/4.1 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8, d9, d15
    1: (2.0, 5.453, 7.0, 45.17355),
    2: (11.568, 4.308, 4.0, 51.81743),
    3: (28.334, 3.0, 1.0, 58.62453),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, 1.5971e-06, 0.0, 0.0, 0.0, 0.0),
    3: (0.0, 1.4024e-06, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, -2.1367e-06, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, 2.7943e-06, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, 7.8582e-06, 7.6711e-08, -5.1895e-11, -8.4987e-13, -9.3335e-16),
    8: (0.0, -1.3219e-05, -5.0028e-08, -3.2688e-11, -7.4483e-13, -1.8717e-14),
    10: (0.0, -3.3231e-05, -1.7431e-07, -9.4308e-10, 1.4556e-12, 1.2436e-14),
    11: (0.0, 3.6552e-05, 7.7927e-08, -1.6128e-09, -9.5807e-13, -9.0646e-15),
    12: (0.0, -2.9043e-06, -3.1139e-09, -3.6333e-11, -4.5526e-13, 1.1594e-16),
    14: (0.0, -8.774e-06, -6.4534e-09, -4.8452e-10, -2.8426e-12, -1.5759e-14),
}  # fmt: skip


def rows(d4, d8, d9, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (32.996, 1.7, 1.84666),  # 1
        (26.111, 3.0, None),
        (31.621, 8.0, 1.671),
        (101.413, d4, None),
        (-219.89, 2.5, 1.7725),  # 5
        (11.489, 3.914, None),
        (19.208, 3.0, 1.78472),
        (34.08, d8, None),
        (0.0, d9, None),
        (17.484, 3.5, 1.5168),  # 10
        (-337.908, 1.0, None),
        (105.888, 3.5, 1.5168),
        (-20.285, 1.0, None),
        (27.001, 2.868, 1.84666),
        (14.169, d15, None),  # 15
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
