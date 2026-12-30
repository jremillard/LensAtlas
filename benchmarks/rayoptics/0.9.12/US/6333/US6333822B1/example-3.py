"""Zoom lens, 8 elements, 36.5992 to 133 mm, f/5.11 to 12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d10, d14
    1: (1.3, 14.5266, 10.7513),
    2: (3.9507, 9.979, 22.4198),
    3: (6.1316, 8.0891, 28.8572),
    4: (8.545, 6.2863, 36.2464),
    5: (11.2893, 4.5479, 44.2409),
    6: (14.0822, 2.8587, 53.1373),
    7: (17.7807, 0.8, 64.0658),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-4.6946, -5.2623e-05, -2.0181e-07, 3.0244e-08, -7.5987e-11),
    11: (10.0, 2.0592e-05, -2.2486e-07, -3.8811e-09, -1.3334e-10),
    12: (-1.6255, -3.9639e-06, 2.59e-07, -1.912e-09, -1.3334e-10),
}  # fmt: skip


def rows(d3, d10, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (33.7165, 3.4, 1.497),  # 1
        (-31.6639, 0.8, 1.8061),
        (-59.8997, d3, None),
        (-17.9127, 0.8, 1.834),
        (6.1763, 2.85, 1.71736),  # 5
        (-50.6011, 1.9, None),
        (0.0, 2.1, None),
        (40.3264, 3.0, 1.5145),
        (-7.1815, 0.8, 1.80518),
        (-9.4761, d10, None),  # 10
        (982.0645, 2.75, 1.68893),
        (-44.8123, 4.95, None),
        (-10.7517, 1.0, 1.755),
        (-840.6133, d14, None),  # 14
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
table = rows(*POSITIONS[6])
lens = build(table)
out["f_6"] = focal_length(lens)
out["bf_6"] = focus(lens)
table = rows(*POSITIONS[7])
lens = build(table)
out["f_7"] = focal_length(lens)
out["bf_7"] = focus(lens)
print(json.dumps(out))
