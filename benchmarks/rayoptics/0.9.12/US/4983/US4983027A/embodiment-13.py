"""Zoom lens, 11 elements, 29.4 to 100 mm, f/4.12 to 8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d15, d20
    1: (1.7, 12.992, 6.012385),
    2: (10.283, 7.292, 20.71848),
    3: (22.758, 2.1, 38.92593),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    10: (0.0, -0.00051015, -4.0816e-08, -4.5509e-07, 8.2539e-10, 3.575e-11),
    16: (0.0, 0.00010466, 1.4044e-07, 2.1183e-10, -4.3643e-10, 3.258e-12),
}  # fmt: skip


def rows(d5, d15, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (65.641, 1.2, 1.84666),  # 1
        (35.698, 2.7, 1.5168),
        (-316.395, 0.12, None),
        (19.249, 2.3, 1.51823),
        (33.351, d5, None),  # 5
        (-45.214, 1.0, 1.7725),
        (11.186, 0.325, None),
        (11.162, 1.8, 1.8335),
        (25.964, 2.5, None),
        (734.263, 1.3, 1.4914),  # 10
        (-21.011, 1.15, None),
        (-28.986, 1.0, 1.80518),
        (42.703, 0.015, None),
        (27.248, 4.0, 1.6),
        (-8.897, d15, None),  # 15
        (-17.663, 2.0, 1.4914),
        (-11.565, 1.711, None),
        (-9.642, 1.2, 1.7545),
        (55.217, 2.3, 1.84666),
        (-145.145, d20, None),  # 20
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
