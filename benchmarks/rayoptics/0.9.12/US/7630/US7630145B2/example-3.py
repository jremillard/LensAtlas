"""Zoom lens, 28 elements, 4.55 to 54.6 mm, f/1.9 to 2.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 33
EPD = 0.23  # no value depends on it

POSITIONS = {  # d20, d29, d32, d53
    1: (0.83, 42.6, 8.0, 6.864663),
    2: (18.45, 22.55, 10.44, 6.855305),
    3: (44.9, 5.26, 1.26, 6.89603),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    1: (9.802, -6.691e-06, 6.174e-07, 4.035e-09, -1.168e-10, -1.461e-12, -1.49e-14, 4.759e-16, -1.389e-17),
    13: (0.9788, -4.935e-07, 1.903e-07, 2.496e-09, -5.249e-11, -4.198e-12, 1.34e-13, -3.715e-16, -2.22e-17),
}  # fmt: skip


def rows(d20, d29, d32, d53):
    """Surfaces 1 to 53: radius (0 is flat), thickness, index."""
    return [
        (172.83, 2.5, 1.816),  # 1
        (37.7, 17.6, None),
        (315.25, 1.85, 1.7725),
        (61.14, 13.12, None),
        (-150.43, 1.75, 1.7725),  # 5
        (433.62, 0.2, None),
        (93.95, 6.59, 1.76182),
        (-3262.14, 1.67, None),
        (1225.16, 5.96, 1.62041),
        (-117.95, 11.0, None),  # 10
        (803.53, 8.41, 1.497),
        (-71.55, 1.65, 1.801),
        (-157.04, 4.37, None),
        (129.91, 1.65, 2.0033),
        (54.95, 11.65, 1.497),  # 15
        (-246.78, 0.2, None),
        (126.87, 7.22, 1.618),
        (-151.76, 0.2, None),
        (70.8, 7.48, 1.618),
        (-499.53, d20, None),  # 20
        (42.44, 0.75, 1.883),
        (12.77, 5.53, None),
        (-61.16, 5.92, 1.80518),
        (-12.47, 0.8, 1.816),
        (59.11, 0.2, None),  # 25
        (23.67, 3.71, 1.53172),
        (-128.93, 0.49, None),
        (-59.77, 0.8, 1.883),
        (-125.24, d29, None),
        (-24.91, 0.75, 1.755),  # 30
        (71.17, 2.45, 1.8081),
        (-124.7, d32, None),
        (0.0, 1.4, None),
        (137.23, 4.32, 1.58913),
        (-41.12, 0.2, None),  # 35
        (2263.5, 2.25, 1.6485),
        (-119.01, 0.2, None),
        (59.41, 6.22, 1.51742),
        (-33.24, 1.2, 1.83481),
        (-23001.92, 32.0, None),  # 40
        (70.09, 4.75, 1.6485),
        (-48.64, 4.23, None),
        (-48.09, 1.2, 1.883),
        (24.84, 6.31, 1.51633),
        (-49.81, 0.27, None),  # 45
        (43.67, 7.02, 1.48749),
        (-24.03, 1.2, 1.883),
        (-812.79, 1.22, None),
        (84.61, 5.1, 1.62041),
        (-34.53, 4.0, None),  # 50
        (0.0, 33.0, 1.60859),
        (0.0, 13.2, 1.5168),
        (0.0, d53, None),  # 53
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
