"""Zoom lens, 10 elements, 4.33 to 49.39 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11  # not given in the patent
EPD = 0.22  # no value depends on it

POSITIONS = {  # d5, d10, d12, d16, d18
    1: (1.1, 19.6, 5.85, 6.7, 0.9016367),
    2: (11.61, 9.09, 2.66, 9.89, 0.9126093),
    3: (17.7, 3.0, 5.05, 7.5, 0.8617756),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-1.2483, 0.00040978, -1.0641e-05, 2.5994e-07, 0.0),
    10: (0.002208, -1.7389e-05, 1.0534e-05, -2.5511e-06, 1.0458e-07),
    11: (-2.917, 5.1991e-05, 1.5165e-06, -9.6374e-08, 1.3842e-09),
    13: (-0.20522, -0.0001421, -1.1186e-06, 2.9435e-08, -2.5033e-10),
    16: (-0.21247, 0.00015486, -1.1866e-06, 4.4687e-08, -7.8601e-10),
}  # fmt: skip


def rows(d5, d10, d12, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (38.013, 0.8, 1.84666),  # 1
        (20.25, 6.1, 1.6968),
        (-233.449, 0.2, None),
        (17.672, 3.2, 1.4996),
        (38.993, d5, None),  # 5
        (-57.362, 0.55, 1.72916),
        (4.958, 2.65, None),
        (-9.687, 1.1, 1.51),
        (7.272, 2.4, 1.583),
        (-39.88, d10, None),  # 10
        (16.493, 2.9, 1.4996),
        (-40.095, d12, None),
        (14.509, 4.7, 1.4996),
        (-9.866, 1.3, 1.583),
        (10.776, 4.7, 1.4996),  # 15
        (-10.46, d16, None),
        (0.0, 4.9, 1.51633),
        (0.0, d18, None),  # 18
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
