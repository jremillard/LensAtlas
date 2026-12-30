"""Zoom lens, 5 elements, 31 to 57.9 mm, f/6 to 7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.1  # nm
STOP = 4
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8, d10
    1: (2.8, 6.612, 8.81),
    2: (4.496, 4.914, 13.13),
    3: (5.746, 3.664, 17.29),
    4: (6.712, 2.699, 21.38),
    5: (7.51, 1.9, 25.6),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    1: (0.0, -8.573e-06, 7.7117e-07, -7.0218e-08, 2.9756e-09, -5.0403e-11, -2.724e-13, 1.9135e-14, -1.6964e-16),
    6: (0.0, 7.157e-05, 3.8906e-06, -4.44e-07, 4.7787e-08, -2.8556e-09, 9.5031e-11, -1.5807e-12, 9.7372e-15),
    9: (-1.001539, 2.5054e-05, -2.6217e-06, 1.543e-07, -4.8344e-09, 5.8777e-11, 3.5118e-13, -1.568e-14, 1.1055e-16),
}  # fmt: skip


def rows(d4, d8, d10):
    """Surfaces 1 to 10: radius (0 is flat), thickness, index."""
    return [
        (11.955, 3.9, 1.587),  # 1
        (-41.777, 0.95, 1.669),
        (23.258, 4.95, None),
        (0.0, d4, None),
        (-6.7, 1.9, 1.595),  # 5
        (-7.769, 0.19, None),
        (37.692, 3.003, 1.51),
        (-13.4, d8, None),
        (-10.082, 1.2, 1.727),
        (-118.703, d10, None),  # 10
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
out["bf_5"] = focus(lens)
print(json.dumps(out))
