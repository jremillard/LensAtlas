"""Zoom lens, 13 elements, 68 to 36 mm, f/2.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d15, d19, d25
    1: (0.45, 15.4, 2.83, 62.070131),
    2: (13.1, 9.08, 9.15, 56.796219),
    3: (37.85, 2.76, 15.47, 51.511743),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 9.86e-07, -1.18e-09, 3.16e-12, -2.8e-15),
}  # fmt: skip


def rows(d8, d15, d19, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (164.458, 2.2, 1.7725),  # 1
        (37.504, 5.59, None),
        (304.257, 1.95, 1.68893),
        (2079.191, 8.8, None),
        (-829.587, 1.8, 1.883),  # 5
        (59.891, 1.57, None),
        (59.299, 3.15, 1.84666),
        (214.128, d8, None),
        (84.438, 1.5, 1.84666),
        (34.234, 5.96, 1.71299),  # 10
        (-237.135, 0.15, None),
        (56.738, 4.05, 1.804),
        (317.349, 0.15, None),
        (58.954, 4.09, 1.6968),
        (452.955, d15, None),  # 15
        (-141.764, 3.69, 1.78472),
        (-34.023, 1.19, 1.6968),
        (54.814, 2.67, None),
        (0.0, d19, None),
        (-63.293, 1.72, 1.84666),  # 20
        (55.903, 2.15, None),
        (-541.018, 2.76, 1.6968),
        (-45.263, 0.15, None),
        (97.106, 4.47, 1.71299),
        (-56.387, d25, None),  # 25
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
