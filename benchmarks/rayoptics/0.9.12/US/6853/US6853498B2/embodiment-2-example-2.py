"""Zoom lens for a digital camera, 5.1-14.76 mm, embodiment 2, example 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.26  # no value depends on it

POSITIONS = {  # d4, d9, d11, d13
    1: (15.197, 4.914, 2.701, 1.000048),
    2: (6.244, 11.173, 1.926, 1.000048),
    3: (2.263, 16.599, 2.148, 1.000048),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.000249183, -4.66999e-06, 9.97049e-08, -1.47116e-09),
    2: (-0.763131, 0.000180018, -2.05581e-06, 1.30438e-07, -8.43422e-09),
    6: (-1.654745, 0.000870252, -0.000176186, 1.14168e-05, -2.43845e-06),
    7: (-7.452787, -0.000146634, -0.000211278, 4.98829e-06, -1.11244e-06),
}  # fmt: skip


def rows(d4, d9, d11, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (-47.086, 1.2, 1.8061),  # 1
        (5.076, 1.45, None),
        (9.205, 2.0, 1.8052),
        (150.926, d4, None),
        (0.0, 0.6, None),  # 5
        (4.456, 2.11, 1.6935),
        (-14.915, 0.08, None),
        (8.031, 0.74, 1.8467),
        (3.104, d9, None),
        (18.464, 1.57, 1.5168),  # 10
        (-18.464, d11, None),
        (0.0, 2.0, 1.5168),
        (0.0, d13, None),  # 13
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
