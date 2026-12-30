"""Zoom lens, 9 elements, 1 to 7.6 mm, f/1.85 to 2.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d19
    1: (0.2, 2.5, 1.110387),
    2: (2.49, 0.21, 1.114505),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, -0.02383, 0.01136, -0.01621),
    17: (0.0, -0.009301, 0.01022, -0.0372),
}  # fmt: skip


def rows(d5, d10, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (5.765, 0.1562, 1.80518),  # 1
        (2.765, 0.5625, 1.60311),
        (30.627, 0.0417, None),
        (2.864, 0.4167, 1.7725),
        (8.578, d5, None),  # 5
        (4.004, 0.125, 1.883),
        (0.767, 0.4543, None),
        (-1.421, 0.125, 1.51742),
        (1.221, 0.2917, 1.84666),
        (44.58, d10, None),  # 10
        (0.0, 0.2188, None),
        (4.879, 0.4792, 1.58313),
        (-3.472, 1.0, None),
        (2.982, 0.1458, 1.84666),
        (1.256, 0.0103, None),  # 15
        (1.304, 0.875, 1.58313),
        (-2.467, 0.8333, None),
        (0.0, 0.8333, 1.51633),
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
print(json.dumps(out))
