"""Zoom lens, 16 elements, 7.31 to 74.15 mm, f/2.73 to 5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.37  # no value depends on it

POSITIONS = {  # d5, d13, d20, d25, d32
    1: (2.7953, 25.5561, 12.8639, 5.0135, 0.986104),
    2: (30.3814, 8.6466, 3.9223, 21.9932, 0.9862),
    3: (48.0353, 2.6048, 2.8261, 36.346, 0.986417),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    22: (5.5279, 4.8222e-05, -2.9856e-08, 3.3439e-09, -2.5394e-11),
}  # fmt: skip


def rows(d5, d13, d20, d25, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, index."""
    return [
        (125.6867, 1.8, 1.84666),  # 1
        (67.8325, 7.05, 1.6968),
        (5219.0416, 0.1, None),
        (49.8182, 5.85, 1.49782),
        (151.8211, d5, None),  # 5
        (60.2359, 1.2, 1.83481),
        (11.4013, 5.0, None),
        (-44.0857, 1.2, 1.804),
        (22.0419, 1.4, None),
        (19.3196, 4.05, 1.84666),  # 10
        (-32.2769, 0.5, None),
        (-22.2314, 0.8, 1.804),
        (78.4505, d13, None),
        (0.0, 0.8, None),
        (30.2774, 0.8, 1.8061),  # 15
        (16.9537, 3.2, 1.49782),
        (-38.4719, 1.0, None),
        (20.0239, 3.25, 1.48749),
        (-16.3449, 0.9, 1.56384),
        (40.4349, d20, None),  # 20
        (33.8057, 4.05, 1.58913),
        (-31.5525, 0.1, None),
        (13.5, 3.4, 1.618),
        (-97.1544, 1.1, 1.7495),
        (10.7948, d25, None),  # 25
        (19.6813, 3.5, 1.497),
        (123.6358, 2.0, 1.80518),
        (100.0002, 4.1093, None),
        (0.0, 1.72, 1.54437),
        (0.0, 0.96, None),  # 30
        (0.0, 0.5, 1.5168),
        (0.0, d32, None),  # 32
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
