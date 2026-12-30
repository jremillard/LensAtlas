"""Zoom lens, 7 elements, 36 to 68 mm, f/4.82 to 7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d14
    1: (22.241, 27.520073),
    2: (11.67, 35.46821),
    3: (4.001, 46.359806),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -2.5258e-06, 9.5586e-09, -1.4887e-10, 0.0),
    6: (0.0, -3.1976e-05, -4.7847e-08, -3.2988e-09, 2.5768e-11),
}  # fmt: skip


def rows(d4, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (93.067, 1.5, 1.7725),  # 1
        (17.345, 4.8, None),
        (20.258, 2.9, 1.80518),
        (29.896, d4, None),
        (0.0, 1.0, None),  # 5
        (12.032, 4.33, 1.48749),
        (-40.749, 1.62, None),
        (-22.492, 1.2, 1.80518),
        (59.885, 2.14, 1.56444),
        (-28.101, 3.6, None),  # 10
        (-210.785, 2.49, 1.84666),
        (-36.981, 7.64, None),
        (-8.94, 1.5, 1.72916),
        (-17.483, d14, None),  # 14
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
