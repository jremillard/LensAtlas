"""Zoom lens for a 35 mm camera, 7 elements, 41.56 to 71 mm, f/3.6 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d14
    1: (27.1, 39.89),
    2: (12.7, 46.63),
    3: (1.0, 55.99),
}

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10, A11, A12
    13: (-50.3475, -3.35976e-05, 1.39115e-06, 3.54187e-07, 1.51775e-08, -3.00018e-09, -7.35689e-10, -8.81076e-11, 4.96835e-12, 1.03e-12),
    14: (-321.565, 3.77064e-05, 1.8847e-06, -1.51047e-07, -2.8071e-08, -1.84619e-09, -1.63467e-11, 6.37356e-12, -2.69814e-12, 4.22031e-13),
}  # fmt: skip


def rows(d4, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (1976.553, 1.6, 1.717),  # 1
        (24.44, 5.01, None),
        (28.903, 3.5, 1.71736),
        (59.106, d4, None),
        (27.119, 3.0, 1.60311),  # 5
        (-235.468, 0.2, None),
        (21.552, 3.0, 1.60311),
        (80.994, 3.0, None),
        (-355.423, 6.52, 1.80518),
        (15.666, 3.23, None),  # 10
        (31.075, 2.5, 1.6727),
        (-52.591, 0.46, None),
        (-33.592, 1.0, 1.67003),
        (-74.622, d14, None),  # 14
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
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
