"""Zoom lens, 9 elements, 5.76 to 14.75 mm, f/2.8 to 5.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.29  # no value depends on it

POSITIONS = {  # d6, d7, d18, d20
    1: (12.201, 10.453, 3.646, -0.0002928133),
    2: (9.247, 9.603, 4.496, -0.0002027514),
    3: (7.135, 8.753, 5.346, -0.0003467047),
    4: (4.519, 7.052, 7.047, -0.0006911485),
    5: (2.9, 4.501, 9.598, -0.000327847),
    6: (2.9, 1.1, 12.999, -0.001371721),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 9.806e-05, 6.76e-07, 1.711e-08),
}  # fmt: skip


def rows(d6, d7, d18, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (12.093, 1.2, 1.6691),  # 1
        (5.738, 4.381, None),
        (-27.439, 1.1, 1.834),
        (13.687, 0.748, None),
        (13.013, 2.305, 1.80518),  # 5
        (-162.028, d6, None),
        (0.0, d7, None),
        (23.881, 2.004, 1.816),
        (-55.291, 0.1, None),
        (13.847, 2.6, 1.48749),  # 10
        (-13.847, 1.0, 1.80518),
        (-53.397, 4.678, None),
        (13.711, 1.0, 1.84666),
        (7.373, 0.991, None),
        (30.093, 2.0, 1.61772),  # 15
        (-78.471, 1.182, None),
        (13.391, 2.0, 1.83481),
        (21.092, d18, None),
        (0.0, 5.0, 1.51633),
        (0.0, d20, None),  # 20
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
print(json.dumps(out))
