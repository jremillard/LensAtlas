"""Zoom lens, 11 elements, 6.39276 to 62.69856 mm, f/2.8312 to 3.6378. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.32  # no value depends on it

POSITIONS = {  # d6, d11, d12, d18, d20
    1: (1.0, 23.39792, 5.07989, 3.98154, 4.90317),
    2: (13.04307, 11.35485, 0.9853, 5.27954, 7.69977),
    3: (22.19804, 2.2, 0.8, 10.92973, 2.2348),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-0.9699, -1.0395e-05, -5.3998e-07, 5.0966e-09, 0.0),
    19: (0.4544, -0.00018492, -1.3019e-05, 9.8312e-07, -2.4051e-08),
    20: (29.7574, -0.00013922, -1.3125e-05, 1.0653e-06, -2.2655e-08),
}  # fmt: skip


def rows(d6, d11, d12, d18, d20):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (45.5895, 1.8, 1.84666),  # 1
        (30.6401, 0.16, None),
        (31.5313, 6.15, 1.497),
        (-476.4638, 0.15, None),
        (26.4, 4.25, 1.618),  # 5
        (100.7281, d6, None),
        (116.611, 1.1, 1.883),
        (8.5804, 4.2, None),
        (-22.0814, 0.85, 1.51823),
        (10.6621, 3.55, 1.84666),  # 10
        (60.064, d11, None),
        (0.0, d12, None),
        (6.7969, 3.5, 1.497),
        (-11.6908, 0.8, 1.801),
        (-16.7603, 0.2, None),  # 15
        (11.5899, 2.2, 1.618),
        (65.8021, 0.8, 1.762),
        (4.9647, d18, None),
        (10.1974, 2.9, 1.497),
        (-37.6218, d20, None),  # 20
        (0.0, 1.2, 1.51633),
        (0.0, 1.1, 1.54771),
        (0.0, 0.8, None),
        (0.0, 0.75, 1.51633),
        (0.0, 1.2, None),  # 25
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
