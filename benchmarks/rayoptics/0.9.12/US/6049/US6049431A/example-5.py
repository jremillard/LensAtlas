"""Zoom lens, 9 elements, 1 to 11.97 mm, f/2.05 to 2.56. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d12, d15, d21
    1: (0.19, 5.14, 2.38, 1.051591),
    2: (3.97, 1.36, 0.81, 2.618956),
    3: (5.03, 0.3, 1.18, 2.25135),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (-1.979, -0.0001431, -8.619e-05, -0.0002057, 5.746e-05),
    19: (-4.936, -0.008851, -0.001521, -0.002223, -0.000509),
}  # fmt: skip


def rows(d6, d12, d15, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (14.414, 0.42, 1.922862),  # 1
        (7.987, 1.53, None),
        (10.014, 1.48, 1.603112),
        (-20.175, 0.06, None),
        (5.394, 0.76, 1.696797),  # 5
        (13.464, d6, None),
        (18.014, 0.18, 1.882997),
        (1.872, 0.68, None),
        (-2.487, 0.18, 1.696797),
        (3.299, 0.27, None),  # 10
        (3.871, 0.39, 1.84666),
        (55.825, d12, None),
        (0.0, 0.33, None),
        (3.495, 0.67, 1.583126),
        (-16.835, d15, None),  # 15
        (3.411, 0.21, 1.84666),
        (1.602, 0.05, None),
        (1.738, 0.94, 1.583126),
        (-4.216, 1.21, None),
        (0.0, 1.17, 1.51633),  # 20
        (0.0, d21, None),  # 21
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
