"""Zoom lens, 7 elements, 39.9011 to 129.0071 mm, f/5.23 to 12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d9, d13
    1: (1.3, 15.4437, 10.4618),
    2: (5.5244, 7.2327, 34.2273),
    3: (7.5843, 5.0473, 43.9949),
    4: (12.2785, 1.0, 65.3252),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (5.6429, 4.3684e-05, 3.8891e-06, -1.4583e-07, 5.0827e-09),
    9: (-2.2589, 3.5316e-05, 4.7201e-06, -1.9727e-07, 6.3548e-09),
    10: (-10.0, 3.2681e-05, 1.1056e-06, -1.9727e-08, 1.2038e-10),
    11: (-0.3404, -2.8972e-05, 1.24e-06, -2.5194e-08, 9.8036e-11),
}  # fmt: skip


def rows(d3, d9, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (26.4241, 3.2, 1.497),  # 1
        (-41.4416, 0.8, 1.69895),
        (-90.8209, d3, None),
        (-16.1776, 0.8, 1.83481),
        (37.1694, 3.0, 1.59551),  # 5
        (-30.1045, 3.25, None),
        (0.0, 1.0, None),
        (35.0282, 2.1, 1.5145),
        (-16.2556, d9, None),
        (-202.7946, 2.4, 1.68893),  # 10
        (-33.8494, 3.85, None),
        (-11.4234, 1.0, 1.804),
        (-187.8519, d13, None),  # 13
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
print(json.dumps(out))
