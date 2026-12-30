"""Zoom lens, 9 elements, 1 to 3 mm, f/2.51 to 4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d12, d14, d19
    1: (2.96, 0.4, 0.91, -0.009294275),
    2: (1.36, 1.81, 0.58, -0.001438233),
    3: (0.31, 3.54, 0.34, -0.003565095),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.0293055, -0.00319778, 0.0021198, -5.70506e-05),
    8: (0.0, -0.0625564, -0.02684, -0.065082, 0.0),
}  # fmt: skip


def rows(d6, d12, d14, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (14.219, 0.24, 1.7432),  # 1
        (6.139, 0.22, None),
        (-26.932, 0.15, 1.7725),
        (1.259, 0.37, None),
        (1.956, 0.39, 1.84666),  # 5
        (5.308, d6, None),
        (0.0, 0.15, None),
        (0.963, 0.42, 1.8061),
        (7.612, 0.15, 1.84666),
        (0.873, 0.25, None),  # 10
        (4.528, 0.27, 1.6968),
        (-2.502, d12, None),
        (3.409, 0.3, 1.58913),
        (-34.71, d14, None),
        (0.0, 0.27, 1.54771),  # 15
        (0.0, 0.15, None),
        (0.0, 0.15, 1.51633),
        (0.0, 0.19, None),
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
