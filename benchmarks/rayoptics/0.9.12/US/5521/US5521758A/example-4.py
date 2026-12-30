"""Zoom lens with image stabilization, 11 elements, 1 to 9.59 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.05  # no value depends on it

POSITIONS = {  # d8, d14, d17, d24
    1: (0.07, 3.25, 1.2036, 0.8455327),
    2: (2.16, 1.16, 0.6136, 1.445747),
    3: (3.05, 0.27, 1.4136, 0.6567193),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -0.0001503, 0.0, 0.0, 0.0),
    16: (3.307, -0.05602, -0.008296, -0.01426, -0.009769),
}  # fmt: skip


def rows(d8, d14, d17, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.2697, 1.58313),  # 1
        (0.0, 0.32, None),
        (5.868, 0.2379, 1.80518),
        (2.992, 1.0311, 1.6228),
        (17.259, 0.0317, None),  # 5
        (3.917, 0.5711, 1.7725),
        (12.69, 0.28, None),
        (0.0, d8, None),
        (10.114, 0.111, 1.7725),
        (1.201, 0.3855, None),  # 10
        (-3.051, 0.111, 1.6968),
        (1.587, 0.1745, None),
        (1.949, 0.2697, 1.84666),
        (8.539, d14, None),
        (0.0, 0.1745, None),  # 15
        (2.34, 0.4442, 1.58313),
        (-9.13, d17, None),
        (2.487, 0.0952, 1.84666),
        (1.213, 0.4759, 1.51633),
        (-8.578, 0.0238, None),  # 20
        (61.497, 0.2697, 1.60311),
        (-4.232, 0.6345, None),
        (0.0, 0.7931, 1.51633),
        (0.0, d24, None),  # 24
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
