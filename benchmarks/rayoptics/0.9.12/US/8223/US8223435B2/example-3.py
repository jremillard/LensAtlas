"""Projection zoom lens, 16 elements, 1 to 2.1 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d7, d9, d12, d14, d24, d30
    1: (0.581, 2.264, 0.375, 0.345, 0.023, -0.001083167),
    2: (0.302, 1.218, 1.019, 0.142, 0.907, -0.01165239),
    3: (0.293, 0.04, 1.269, 0.147, 1.838, -0.02354618),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12
    1: (2.41481, -0.0195122, 0.389318, -0.221177, -0.0372573, 0.0786534, 0.00617284, -0.0205624, -0.00412282, 0.00834529, -0.00168025),
    2: (0.21545, -0.017442, 0.362126, -0.243184, 0.0201088, 0.0209668, 0.00359892, -0.00228955, -0.0012432, 0.00148309, -0.00105939),
    15: (0.0, 0.0, -0.0869374, 0.0, -0.0876185, 0.0, -0.200536, 0.0, 0.465857, 0.0, 0.0),
    16: (0.0, 0.0, -0.050233, 0.0, -0.0301175, 0.0, -0.262216, 0.0, 0.390774, 0.0, 0.0),
    25: (0.0, 0.0, -0.200762, 0.0177669, 0.078307, 0.00511123, -0.018902, 0.000968672, -0.00141954, 0.0, 0.0),
    26: (0.0, 0.0, -0.181453, 0.0327399, 0.0663067, 0.0168995, -0.0164092, -0.0247189, 0.0139104, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d9, d12, d14, d24, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (-2.906, 0.224, 1.491),  # 1
        (-3.029, 0.319, None),
        (-8.748, 0.094, 1.8081),
        (3.432, 0.088, 1.5163),
        (1.28, 0.444, None),  # 5
        (-2.967, 0.078, 1.497),
        (4.062, d7, None),
        (4.475, 0.265, 1.8052),
        (-4.109, d9, None),
        (2.702, 0.212, 1.6477),  # 10
        (-2.166, 0.058, 1.8052),
        (-4.573, d12, None),
        (-1.657, 0.052, 1.7725),
        (19.873, d14, None),
        (-4.013, 0.217, 1.5686),  # 15
        (-1.271, 0.009, None),
        (14.624, 0.059, 1.8061),
        (1.529, 0.35, 1.497),
        (-1.381, 0.038, None),
        (-1.139, 0.07, 1.8061),  # 20
        (2.434, 0.344, 1.497),
        (-2.202, 0.01, None),
        (6.144, 0.477, 1.497),
        (-1.396, d24, None),
        (-4.553, 0.156, 1.491),  # 25
        (-52.392, 0.014, None),
        (-8.957, 0.205, 1.8052),
        (-2.688, 1.874, None),
        (0.0, 1.69, 1.5163),
        (0.0, d30, None),  # 30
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
