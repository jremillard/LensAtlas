"""Zoom lens, 12 elements, 18.55 to 53.4 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.93  # no value depends on it

POSITIONS = {  # d3, d9, d11, d18, d22
    1: (1.847, 15.874, 2.51, 5.708, 21.07),
    2: (12.0, 8.822, 2.769, 4.541, 29.455),
    3: (25.328, 2.026, 3.82, 3.362, 45.509),
}

ASPHERES = {  # surface: K, A4, A6
    20: (-1.0, 7.56671e-05, 3.60183e-07),
}  # fmt: skip


def rows(d3, d9, d11, d18, d22):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (66.259, 2.0, 1.80518),  # 1
        (39.809, 4.93, 1.6968),
        (860.809, d3, None),
        (79.706, 1.2, 1.713),
        (10.645, 6.4, None),  # 5
        (-51.94, 1.1, 1.6779),
        (27.617, 0.19, None),
        (18.534, 4.41, 1.80518),
        (82.504, d9, None),
        (132.15, 1.8, 1.6779),  # 10
        (-37.919, d11, None),
        (0.0, 0.1, None),
        (13.288, 3.43, 1.51633),
        (-32.398, 0.68, 1.80518),
        (59.635, 3.27, None),  # 15
        (122.239, 2.59, 1.8061),
        (-18.348, 0.55, 1.7432),
        (50.261, d18, None),
        (30.419, 3.32, 1.58313),
        (-27.758, 1.69, None),  # 20
        (-24.094, 1.56, 1.79952),
        (-402.408, d22, None),
        (0.0, 2.24, 1.51633),
        (0.0, 0.1, None),  # 24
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
