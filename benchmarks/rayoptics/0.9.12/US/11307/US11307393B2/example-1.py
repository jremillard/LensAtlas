"""Zoom lens, 18 elements, 16.5 to 48.6 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.82  # no value depends on it

POSITIONS = {  # d5, d12, d15, d21, d24, d29
    1: (1.0, 5.987, 29.148, 3.38, 10.469, 36.361991),
    2: (6.434, 7.273, 11.186, 9.219, 4.634, 49.516007),
    3: (31.516, 9.41, 4.067, 12.327, 1.527, 59.480005),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.61683e-05, -2.82648e-08, 4.04557e-11, -1.8801e-14),
    12: (0.0, 4.6999e-06, -9.81276e-09, -5.19004e-11, 4.01179e-13),
    17: (0.0, -9.89042e-06, -5.22417e-09, -3.25786e-11, 5.66871e-14),
    18: (0.0, -3.00384e-06, -3.99768e-09, -4.11839e-11, 3.58618e-14),
    28: (0.0, -6.28769e-06, 1.27418e-08, -1.65986e-10, 5.48898e-13),
    29: (0.0, -3.21298e-06, -1.46508e-08, -8.5546e-11, -9.52581e-14),
}  # fmt: skip


def rows(d5, d12, d15, d21, d24, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (444.922, 2.0, 1.84666),  # 1
        (119.286, 4.81, 1.72916),
        (517.614, 0.15, None),
        (60.346, 6.5, 1.755),
        (177.527, d5, None),  # 5
        (123.26, 0.1, 1.5297),
        (67.227, 1.5, 1.7725),
        (15.727, 8.82, None),
        (-47.511, 1.7, 1.83481),
        (108.989, 4.86, 1.74077),  # 10
        (-49.54, 0.1, 1.5297),
        (-50.382, d12, None),
        (-43.191, 0.9, 1.713),
        (36.368, 2.83, 1.90366),
        (1014.485, d15, None),  # 15
        (0.0, 1.3, None),
        (40.844, 5.72, 1.497),
        (-58.146, 0.2, None),
        (59.425, 6.16, 1.603),
        (-39.266, 1.8, 1.84666),  # 20
        (-67.092, d21, None),
        (-119.956, 1.5, 1.801),
        (19.726, 4.42, 1.92286),
        (48.277, d24, None),
        (37.619, 1.0, 2.001),  # 25
        (16.997, 5.95, 1.497),
        (143.659, 1.69, None),
        (49.008, 8.14, 1.497),
        (-32.352, d29, None),  # 29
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
