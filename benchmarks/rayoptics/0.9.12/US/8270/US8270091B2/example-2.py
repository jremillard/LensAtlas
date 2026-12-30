"""Projection lens with variable focal length, 8 elements, 1 mm, f/2.04. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.05  # no value depends on it

POSITIONS = {  # d4, d9, d19
    1: (1.096, 0.109, 0.0006426566),
    2: (0.574, 0.386, 0.001391338),
    3: (1.078, 0.109, 0.0004528665),
    4: (0.555, 0.386, 0.001587517),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    3: (0.0, -0.037887, 0.96035, -0.34034, -0.85506, 0.40211, 0.79494, -0.61422, 0.06562),
    4: (0.0, -0.0071676, 0.81755, -0.11347, -0.43721, -0.57201, 0.51001, 1.2359, -1.0301),
}  # fmt: skip


def rows(d4, d9, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (38.438, 0.071, 1.497),  # 1
        (1.471, 0.415, None),
        (-7.008, 0.174, 1.5101),
        (3.727, d4, None),
        (2.332, 0.247, 1.804),  # 5
        (-11.187, 0.923, None),
        (0.0, 0.989, None),
        (7.12, 0.132, 1.755),
        (-2.049, d9, None),
        (-1.089, 0.054, 1.8467),  # 10
        (3.708, 0.195, None),
        (-1.616, 0.283, 1.7292),
        (-1.425, 0.037, None),
        (11.526, 0.317, 1.6968),
        (-1.569, 0.011, None),  # 15
        (1.787, 0.242, 1.6204),
        (8.229, 0.701, None),
        (0.0, 1.205, 1.5163),
        (0.0, d19, None),  # 19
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
