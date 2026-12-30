"""Zoom eyepiece, 8 elements, 65.52 to 25.7 mm, f/4.7 to 1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d6, d15
    1: (19.29, 3.35, 41.350346),
    2: (10.96, 11.68, 38.681221),
}

ASPHERES = {  # surface: K, A4, A6
    5: (0.0, 9.89e-05, 1.667e-06),
    8: (0.0, 1.564e-05, 0.0),
}  # fmt: skip


def rows(d2, d6, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (30.897, 3.0, 1.7725),  # 1
        (-329.08, d2, None),
        (-16.5, 1.5, 1.744),
        (21.086, 2.33, None),
        (-16.841, 1.5, 1.49176),  # 5
        (-1631.0, d6, None),
        (-127.481, 3.5, 1.49176),
        (-37.552, 0.2, None),
        (-3228.0, 7.5, 1.60311),
        (-40.0, 0.2, None),  # 10
        (619.8, 3.5, 1.80518),
        (45.0, 15.0, 1.6516),
        (-45.0, 0.2, None),
        (55.488, 11.0, 1.6516),
        (-157.325, d15, None),  # 15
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
print(json.dumps(out))
