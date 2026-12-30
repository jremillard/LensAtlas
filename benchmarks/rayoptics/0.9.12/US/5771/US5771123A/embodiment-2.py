"""Zoom lens, embodiment 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d17, d20, d24
    1: (0.19, 3.61, 1.13, 0.21, 0.9989231),
    2: (2.92, 0.89, 0.63, 0.71, 0.9924221),
    3: (3.69, 0.12, 1.13, 0.21, 0.9855693),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (-4.74807, 0.0277708, -0.0114986, 0.00339503, -0.000184323),
    20: (-440.703, -0.0304198, 0.0708406, -0.0614165, 0.0),
    21: (-121.682, 0.278408, -0.144633, 0.0, 0.0),
    22: (108.476, 0.449553, -0.25051, 0.0658503, 0.0),
}  # fmt: skip


def rows(d5, d10, d17, d20, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (19.036, 0.18, 1.84666),  # 1
        (4.937, 1.07, 1.696797),
        (-19.999, 0.04, None),
        (4.32, 0.64, 1.834807),
        (11.146, d5, None),  # 5
        (11.105, 0.12, 1.882997),
        (1.228, 0.52, None),
        (-1.547, 0.12, 1.658441),
        (1.804, 0.45, 1.846659),
        (-10.12, d10, None),  # 10
        (2.412, 0.49, 1.48749),
        (-11.439, 0.17, None),
        (0.0, 0.38, None),
        (0.0, 0.19, 1.523),
        (0.0, 0.67, 1.4165),  # 15
        (0.0, 0.19, 1.523),
        (0.0, d17, None),
        (1.575, 0.12, 1.84666),
        (0.936, 0.79, 1.6691),
        (-8.267, d20, None),  # 20
        (-4.13, 0.14, 1.6691),
        (9.475, 0.18, None),
        (0.0, 0.83, 1.51633),
        (0.0, d24, None),  # 24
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
