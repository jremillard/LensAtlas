"""Zoom lens, 14 elements, 14.374 to 139.385 mm, f/3.5 to 4.48. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.72  # no value depends on it

POSITIONS = {  # d5, d13, d17, d20, d25
    1: (0.97, 10.996, 1.099, 19.3, 39.076447),
    2: (15.778, 6.556, 17.089, 4.747, 52.333103),
    3: (40.0, 1.21, 20.0, 0.958, 49.142421),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 2.9728e-06, 6.5575e-08, 3.3384e-10, 0.0),
    8: (0.0, -1.3062e-05, -2.5198e-07, -3.8111e-09, 1.2553e-11),
    15: (0.0, -4.9722e-05, 6.9448e-08, 1.9602e-10, -6.3021e-12),
    24: (0.0, -1.5614e-05, 9.3186e-09, -1.2621e-11, 5.0508e-14),
    25: (0.0, 9.7203e-06, 4.7647e-09, -2.3939e-11, 1.2014e-13),
}  # fmt: skip


def rows(d5, d13, d17, d20, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (66.507, 1.6, 1.80518),  # 1
        (45.577, 8.9, 1.497),
        (-600.351, 0.11, None),
        (43.186, 5.35, 1.48749),
        (137.297, d5, None),  # 5
        (77.493, 0.9, 1.7725),
        (14.175, 5.378, None),
        (-36.814, 0.7, 1.7725),
        (22.348, 0.1, None),
        (18.452, 3.85, 1.84666),  # 10
        (-149.493, 1.277, None),
        (-23.224, 0.734, 1.6968),
        (190.053, d13, None),
        (0.0, 0.6, None),
        (23.051, 3.65, 1.497),  # 15
        (-13.952, 0.55, 1.80518),
        (-17.908, d17, None),
        (-32.173, 1.95, 1.84666),
        (-16.991, 0.7, 1.7725),
        (85.334, d20, None),  # 20
        (54.213, 7.0, 1.6968),
        (-28.881, 0.7, 1.7552),
        (213.399, 0.1, None),
        (35.509, 7.35, 1.497),
        (-27.183, d25, None),  # 25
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
