"""Zoom lens, 6 elements, 3 to 8.55 mm, f/3.5 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.15  # no value depends on it

POSITIONS = {  # d8, d12, d14
    1: (7.467, 2.0, 1.756),
    2: (3.934, 6.487, 0.802),
    3: (0.199, 2.979, 8.044),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -0.0011894, -6.4623e-06, -1.6614e-05),
    9: (0.0, -0.0024657, -0.00027308, -0.00013194),
    10: (0.0, 0.0074043, -0.0026441, 5.0486e-05),
    11: (0.0, 0.0014645, -0.0032565, -0.0001887),
    12: (0.0, 0.00033898, -0.00089082, -0.00013632),
    13: (0.0, -0.0016818, -0.00013073, 1.4445e-05),
    14: (0.0, -0.0017021, -0.00017383, 1.6983e-05),
}  # fmt: skip


def rows(d8, d12, d14):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.5, 1.58913),  # 1
        (3.45, 1.223, None),
        (0.0, 4.303, 1.744),
        (0.0, 0.038, None),
        (-56.809, 0.5, 1.7725),  # 5
        (9.624, 0.1, None),
        (7.518, 0.998, 1.84666),
        (27.936, d8, None),
        (3.652, 2.538, 1.497),
        (-4.384, 0.512, None),  # 10
        (-98.729, 0.626, 1.60641),
        (4.811, d12, None),
        (0.0, 1.03, 1.54358),
        (-11.83, d14, None),
        (0.0, 4.0, 1.744),  # 15
        (0.0, 0.2, None),
        (0.0, 0.5, 1.5168),
        (0.0, 0.2, None),  # 18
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
