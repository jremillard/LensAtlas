"""Zoom lens, 6 elements, 4.78 to 13.68 mm, f/2.88 to 4.92. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.24  # no value depends on it

POSITIONS = {  # d4, d10, d12, d16
    1: (17.39, 3.8, 1.4, 0.6791234),
    2: (7.13, 6.82, 1.6, 0.668074),
    3: (1.4, 12.47, 1.55, 0.6414136),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (1.6049, -5.6777e-05, -4.1981e-06, 6.8347e-07, -1.8321e-08, 2.9743e-10),
    4: (-2.7981, -0.00049966, 5.8725e-06, -6.0808e-07, 2.9267e-08, -7.056e-10),
    8: (-0.83559, 0.00049193, -1.1968e-05, -4.6725e-06, 2.5498e-07, 0.0),
    10: (-0.51743, 0.0015774, 6.1806e-05, -3.4171e-05, 2.2481e-06, 0.0),
    12: (-26.74, -0.00027887, 9.5951e-06, -2.9657e-06, 1.8246e-07, 0.0),
}  # fmt: skip


def rows(d4, d10, d12, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (46.492, 0.8, 1.7725),  # 1
        (5.832, 2.74, None),
        (39.262, 1.95, 1.607),
        (-29.352, d4, None),
        (0.0, 0.4, None),  # 5
        (7.593, 1.6, 1.58913),
        (-20.071, 0.2, None),
        (4.138, 1.73, 1.497),
        (36.672, 0.9, 1.607),
        (2.671, d10, None),  # 10
        (12.124, 1.6, 1.525),
        (-23.122, d12, None),
        (0.0, 1.46, 1.5488),
        (0.0, 0.4, None),
        (0.0, 0.5, 1.51633),  # 15
        (0.0, d16, None),  # 16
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
