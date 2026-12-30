"""Compact camera zoom lens with switching groups, 25-97 mm, embodiment 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d8, d12
    1: (2.3, 11.07, 8.0),
    2: (2.3, 4.3, 35.22),
    3: (0.3, 4.4, 48.17),
    4: (0.3, 2.9, 74.03),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, 0.00010068, -1.2015e-07, 4.3187e-09),
    9: (0.0, 7.1344e-05, 9.4889e-07, 4.1374e-09),
    10: (0.0, -7.6954e-07, 1.4457e-06, -5.2533e-09),
}  # fmt: skip


def rows(d3, d8, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (-14.761, 1.0, 1.883),  # 1
        (15.21, 3.2, 1.7552),
        (-36.554, d3, None),
        (13.453, 3.3, 1.497),
        (-13.453, 1.0, 1.84666),  # 5
        (-73.356, 0.1, None),
        (72.287, 2.7, 1.8044),
        (-17.466, d8, None),
        (-46.466, 2.64, 1.80518),
        (-20.429, 3.3, None),  # 10
        (-9.345, 1.4, 1.7725),
        (-276.303, d12, None),  # 12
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
