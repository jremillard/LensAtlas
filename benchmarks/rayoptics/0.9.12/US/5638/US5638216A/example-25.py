"""Zoom lens, 9 elements, 1 to 11.4 mm, f/1.8 to 2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d11, d14, d20
    1: (0.16, 3.68, 1.35, 0.81121),
    2: (2.32, 1.53, 0.45, 1.709815),
    3: (3.58, 0.26, 1.35, 0.821621),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (2.2539, -0.026949, -0.0034612, -0.0052691, 0.0010941),
    18: (2.5205, 0.002615, -0.0020156, -0.012918, 0.0031896),
}  # fmt: skip


def rows(d5, d11, d14, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (7.3289, 0.2222, 1.84666),  # 1
        (4.2564, 0.9444, 1.60311),
        (-1257.6119, 0.037, None),
        (3.7131, 0.5556, 1.6968),
        (8.8384, d5, None),  # 5
        (6.2649, 0.0926, 1.7725),
        (0.9921, 0.5706, None),
        (-2.0295, 0.0926, 1.6968),
        (4.9998, 0.2037, None),
        (3.1169, 0.2963, 1.84666),  # 10
        (36.3877, d11, None),
        (0.0, 0.2037, None),
        (2.7176, 0.5556, 1.58313),
        (-9.56, d14, None),
        (2.9672, 0.0926, 1.84666),  # 15
        (1.4196, 0.0707, None),
        (1.6523, 0.7222, 1.58313),
        (-3.5114, 1.2037, None),
        (0.0, 0.9815, 1.51633),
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
print(json.dumps(out))
