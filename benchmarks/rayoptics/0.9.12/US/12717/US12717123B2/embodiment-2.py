"""Zoom lens, 29 elements, 7.9 to 1026.97 mm, f/1.76 to 5.34. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 31
EPD = 0.4  # no value depends on it

POSITIONS = {  # d12, d19, d25, d30
    1: (3.91, 278.18, 10.2, 2.96),
    2: (170.96, 77.24, 3.45, 43.61),
    3: (183.51, 2.0, 3.75, 106.0),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    13: (-2.0, 2.85376e-07, 3.44369e-06, -2.62114e-08, 1.75215e-08, -5.36345e-09, 7.54946e-10, -5.7528e-11, 2.14912e-12, -2.11882e-15, -3.63493e-15, 1.84793e-16, -4.8173e-18, 6.35958e-20, -2.42956e-22),
    21: (2.0, -1.58738e-07, 2.64491e-07, -1.5515e-09, 1.64486e-10, -9.40854e-12, 2.8145e-13, -4.09584e-15, -1.53239e-17, 4.65152e-18, -1.64838e-19, 1.98486e-21, -1.42788e-23, 6.0585e-25, -8.46539e-27),
    30: (-238.519, 4.996e-07, 2.47257e-07, -1.93641e-09, 3.38998e-10, -1.30855e-11, 4.88176e-14, 1.12625e-14, -2.01015e-16, -8.21095e-18, 2.2949e-19, 5.19906e-21, -2.08445e-22, 5.36432e-25, 2.48948e-26),
}  # fmt: skip


def rows(d12, d19, d25, d30):
    """Surfaces 1 to 56: radius (0 is flat), thickness, index."""
    return [
        (-1043.825, 5.5, 1.83481),  # 1
        (366.721, 1.5, None),
        (364.032, 28.91, 1.43387),
        (-609.037, 0.2, None),
        (646.639, 15.07, 1.43387),  # 5
        (-1086.757, 21.44, None),
        (372.369, 19.69, 1.43387),
        (-1701.21, 0.25, None),
        (266.948, 18.73, 1.43387),
        (1888.74, 1.6, None),  # 10
        (179.319, 16.25, 1.43875),
        (387.193, d12, None),
        (-218.239, 2.2, 2.0033),
        (32.36, 11.03, None),
        (-40.06, 1.45, 1.8061),  # 15
        (49.409, 12.39, 1.89286),
        (-44.678, 3.76, None),
        (-35.178, 2.0, 1.83481),
        (-70.135, d19, None),
        (152.043, 9.44, 1.788),  # 20
        (-1353.842, 6.22, None),
        (107.185, 17.31, 1.43875),
        (-156.466, 0.5, None),
        (152.341, 2.5, 1.85478),
        (75.362, d25, None),  # 25
        (80.922, 14.65, 1.497),
        (-299.009, 0.5, None),
        (415.877, 2.5, 1.84666),
        (155.921, 6.43, 1.59522),
        (-946.891, d30, None),  # 30
        (0.0, 2.65, None),
        (-964.271, 1.4, 1.883),
        (42.981, 0.58, None),
        (33.712, 4.47, 1.8081),
        (100.338, 4.51, None),  # 35
        (-66.006, 1.5, 1.883),
        (-836.881, 8.65, None),
        (-357.842, 1.5, 1.8919),
        (40.193, 6.16, 1.84666),
        (-272.917, 2.91, None),  # 40
        (-60.533, 1.5, 1.883),
        (67.074, 10.21, 1.51742),
        (-29.932, 8.33, None),
        (55.256, 5.15, 1.53172),
        (-121.213, 1.4, None),  # 45
        (-67.916, 1.5, 1.8919),
        (30.576, 7.87, 1.48749),
        (-82.637, 0.2, None),
        (186.024, 7.44, 1.51633),
        (-29.654, 1.5, 1.883),  # 50
        (-73.503, 0.2, None),
        (90.956, 6.92, 1.54814),
        (-40.757, 10.0, None),
        (0.0, 33.0, 1.60859),
        (0.0, 13.2, 1.51633),  # 55
        (0.0, 13.0, None),  # 56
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
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
