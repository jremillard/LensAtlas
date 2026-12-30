"""Projection zoom lens, 16 elements, 1 to 1.36 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d8, d10, d13, d17, d28, d32
    1: (0.709, 2.125, 0.356, 0.457, 0.024, 0.0002726499),
    2: (0.449, 1.655, 0.678, 0.302, 0.587, -0.001145659),
    3: (0.3401, 1.4943, 0.8929, 0.104, 0.8376, 0.0001955678),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12
    3: (22.92454, -0.01399, 0.14212, 0.07686, -0.21265, 0.05794, 0.0951, -0.0364, -0.04475, 0.03397, -0.00689),
    4: (1.82614, -0.0051, 0.10214, 0.2244, -0.43417, 0.19222, 0.08545, -0.03389, -0.05622, 0.01928, 0.00306),
}  # fmt: skip


def rows(d8, d10, d13, d17, d28, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, index."""
    return [
        (2.58, 0.179, 1.8052),  # 1
        (1.658, 0.382, None),
        (7.745, 0.248, 1.491),
        (3.196, 0.307, None),
        (3.01, 0.102, 1.618),  # 5
        (1.485, 0.681, None),
        (-2.605, 0.089, 1.497),
        (3.113, d8, None),
        (7.541, 0.486, 1.7725),
        (-3.143, d10, None),  # 10
        (3.342, 0.497, 1.5955),
        (-1.597, 0.079, 1.8467),
        (-2.473, d13, None),
        (-2.305, 0.069, 1.7618),
        (-3.584, 0.239, None),  # 15
        (72.995, 0.064, 1.4875),
        (2.205, d17, None),
        (1.675, 0.348, 1.6727),
        (-2.477, 0.037, None),
        (-3.212, 0.079, 1.8061),  # 20
        (1.66, 0.088, None),
        (4.255, 0.269, 1.4875),
        (-2.207, 0.122, None),
        (-1.1, 0.074, 1.8061),
        (2.948, 0.48, 1.497),  # 25
        (-1.69, 0.01, None),
        (10.776, 0.521, 1.497),
        (-1.789, d28, None),
        (4.318, 0.321, 1.6968),
        (-8.437, 1.005, None),  # 30
        (0.0, 1.485, 1.5163),
        (0.0, d32, None),  # 32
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
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
