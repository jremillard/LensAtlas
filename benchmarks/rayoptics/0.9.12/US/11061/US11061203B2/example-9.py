"""Zoom lens, 11 elements, 12 to 72 mm, f/1.75 to 5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.6  # no value depends on it

POSITIONS = {  # d5, d14, d16, d22
    1: (45.38, 1.52, 5.56, 14.25),
    2: (23.48, 4.99, 21.88, 16.36),
    3: (1.58, 30.79, 32.86, 1.49),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    7: (0.0, -5.72822e-06, -5.53282e-08, 6.85585e-10, -2.83359e-12, 4.59793e-15),
    8: (0.0, 1.87082e-05, -4.44276e-08, 5.91147e-10, -2.21901e-12, 3.46366e-15),
}  # fmt: skip


def rows(d5, d14, d16, d22):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (78.372, 2.0, 1.83481),  # 1
        (20.741, 12.27, None),
        (-30.19, 1.5, 1.59522),
        (74.369, 2.42, 1.92286),
        (1067.731, d5, None),  # 5
        (0.0, 0.69, None),
        (25.875, 6.21, 1.58313),
        (-157.352, 0.7, None),
        (52.195, 4.41, 1.53775),
        (-78.215, 1.4, None),  # 10
        (50.077, 1.1, 1.90366),
        (19.789, 0.78, None),
        (20.94, 7.57, 1.43875),
        (-31.077, d14, None),
        (-108.848, 0.8, 1.497),  # 15
        (16.182, d16, None),
        (208.488, 4.23, 1.83481),
        (-70.25, 2.23, None),
        (-40.013, 1.2, 1.78472),
        (-659.355, 0.49, None),  # 20
        (51.723, 5.32, 1.497),
        (-31.93, d22, None),
        (0.0, 1.2, 1.51633),
        (0.0, 4.35, None),  # 24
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
# From surface 22, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[21:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 22, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[21:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 22, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[21:-1])
print(json.dumps(out))
