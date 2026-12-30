"""Zoom lens, 15 elements, 24.5 to 76.49 mm, f/4.5 to 7.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d24, d29
    1: (0.85, 12.83, 9.198901),
    2: (16.915, 5.031, 32.47339),
    3: (22.361, 0.51, 69.736235),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, 1.5173e-05, 1.8351e-07, -1.0833e-09, 2.849e-11),
    27: (0.0, 2.2735e-05, 2.9706e-08, -3.021e-10, 8.3428e-13),
}  # fmt: skip


def rows(d8, d24, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (96.5532, 1.2, 1.6935),  # 1
        (27.7448, 11.655, None),
        (-91.4665, 1.2066, 1.7847),
        (-303.5278, 0.15, None),
        (39.5053, 3.05, 1.58913),  # 5
        (72.7943, 0.15, None),
        (37.1151, 5.02, 1.60311),
        (-206.3245, d8, None),
        (57.4357, 1.0, 1.6779),
        (16.3022, 1.5109, None),  # 10
        (36.9971, 2.764, 1.72151),
        (-33.4657, 1.1015, None),
        (-23.8559, 1.11, 1.834),
        (-125.8813, 4.7035, None),
        (0.0, 3.4988, None),  # 15
        (-21.5971, 2.13, 1.4645),
        (-22.7796, 3.9083, None),
        (-54.9728, 2.5, 1.51821),
        (-18.0505, 0.12, None),
        (52.5661, 0.85, 1.84666),  # 20
        (21.2304, 4.0, 1.56873),
        (-58.4819, 0.895, None),
        (70.2181, 2.5, 1.7725),
        (-204.8691, d24, None),
        (-76.958, 3.317, 1.74),  # 25
        (-25.1526, 1.2613, None),
        (-19.5931, 0.36, 1.52492),
        (-23.2468, 1.32, 1.7725),
        (35.1917, d29, None),  # 29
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
