"""Zoom lens, 11 elements, 39.3 to 165 mm, f/4.5 to 12.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d19
    1: (3.55, 16.39, 9.245686),
    2: (21.02, 5.63, 48.420878),
    3: (26.71, 2.3, 82.862011),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (0.0, 5.0045e-05, -5.3557e-08, 1.0787e-09),
    15: (0.0, 3.5233e-05, -2.9181e-08, 9.7271e-10),
}  # fmt: skip


def rows(d5, d14, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (-30.94, 1.5, 1.7432),  # 1
        (50.847, 4.31, 1.48749),
        (-23.293, 0.1, None),
        (30.306, 2.89, 1.48749),
        (-324.945, d5, None),  # 5
        (-15.058, 1.5, 1.83481),
        (14.343, 2.77, 1.84666),
        (93.709, 0.1, None),
        (20.854, 2.6, 1.84666),
        (12.629, 2.58, 1.60311),  # 10
        (-34.566, 0.1, None),
        (89.002, 2.7, 1.58913),
        (-18.497, 1.0, None),
        (0.0, d14, None),
        (-49.283, 2.02, 1.58547),  # 15
        (-27.261, 5.03, None),
        (-13.55, 1.5, 1.804),
        (52.581, 2.5, 1.80518),
        (-374.546, d19, None),  # 19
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
