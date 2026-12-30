"""Zoom lens, 9 elements, 1 to 3 mm, f/2.5 to 4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d12, d14, d19
    1: (2.7, 0.42, 0.81, -0.01668822),
    2: (1.28, 1.76, 0.46, -0.02992625),
    3: (0.29, 3.27, 0.31, -0.04646212),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 0.0385367, 0.0114007, -0.00068867, 0.00590038),
    8: (0.0, -0.0672801, -0.0458387, -0.074105, -2.20526e-18),
}  # fmt: skip


def rows(d6, d12, d14, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (8.732, 0.14, 1.79952),  # 1
        (1.591, 0.14, None),
        (2.927, 0.22, 1.8061),
        (1.218, 0.23, None),
        (1.615, 0.38, 1.84666),  # 5
        (4.774, d6, None),
        (0.0, 0.14, None),
        (0.932, 0.48, 1.8061),
        (7.556, 0.14, 1.84666),
        (0.824, 0.18, None),  # 10
        (3.445, 0.24, 1.72916),
        (-2.68, d12, None),
        (5.006, 0.31, 1.58913),
        (-7.258, d14, None),
        (0.0, 0.25, 1.54771),  # 15
        (0.0, 0.14, None),
        (0.0, 0.14, 1.51633),
        (0.0, 0.17, None),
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
