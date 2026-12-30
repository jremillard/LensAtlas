"""Zoom lens, 8 elements, 1 to 3 mm, f/2.31 to 3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d13, d17
    1: (2.97523, 0.45285, 0.386283),
    2: (1.29429, 1.37786, 0.386294),
    3: (0.28571, 3.04289, 0.386332),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, -0.0244429, 0.00137675, -0.000974011),
    15: (0.0, 0.0642818, -0.00389958, 0.0121589),
}  # fmt: skip


def rows(d5, d13, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (4.3774, 0.1857, 1.90265),  # 1
        (1.4641, 0.4286, None),
        (-5.5518, 0.1571, 1.51454),
        (1.4586, 0.45, 1.86074),
        (4.2009, d5, None),  # 5
        (0.0, 0.1429, None),
        (2.1779, 0.3357, 1.90265),
        (69.3972, 0.1571, None),
        (1.6061, 0.4357, 1.66755),
        (-2.14, 0.3214, 1.86074),  # 10
        (1.2866, 0.8, None),
        (2.058, 0.3929, 1.79668),
        (23.2383, d13, None),
        (10.5637, 0.3071, 1.79668),
        (-8.8275, 0.1429, None),  # 15
        (0.0, 0.5471, 1.5168),
        (0.0, d17, None),  # 17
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
