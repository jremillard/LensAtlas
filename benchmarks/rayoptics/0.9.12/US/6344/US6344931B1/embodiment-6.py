"""Zoom lens, 8 elements, 8.5 to 25 mm, f/2.6 to 3.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.43  # no value depends on it

POSITIONS = {  # d2, d7, d15, d17
    1: (2.0, 24.2, 5.46, 0.013757),
    2: (10.96, 11.56, 9.14, 0.015271),
    3: (13.34, 2.0, 16.32, 0.020447),
}

ASPHERES = {  # surface: K, A4, A6, A8
    14: (0.0, 1.187e-05, 1.976e-05, -1.868e-07),
    15: (0.0, 0.0003778, 2.325e-05, 0.0),
}  # fmt: skip


def rows(d2, d7, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (50.454, 3.81, 1.48749),  # 1
        (0.0, d2, None),
        (29.491, 1.2, 1.883),
        (9.564, 7.23, None),
        (-24.821, 1.38, 1.64769),  # 5
        (12.727, 3.45, 1.84666),
        (-157.452, d7, None),
        (0.0, 1.0, None),
        (13.589, 2.37, 1.67),
        (-1074.898, 0.1, None),  # 10
        (8.807, 2.89, 1.48749),
        (51.189, 1.0, 1.84666),
        (10.755, 1.69, None),
        (63.478, 1.61, 1.58913),
        (-75.906, d15, None),  # 15
        (0.0, 15.0, 1.51633),
        (0.0, d17, None),  # 17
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
# From surface 15, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[14:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 15, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[14:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 15, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[14:-1])
print(json.dumps(out))
