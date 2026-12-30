"""Zoom lens, 28 elements, 14 to 559.31 mm, f/2.81 to 5.09. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 35
EPD = 0.7  # no value depends on it

POSITIONS = {  # d14, d24, d29, d34
    1: (4.0, 94.47, 23.45, 7.54),
    2: (71.87, 22.21, 30.04, 5.34),
    3: (110.63, 7.37, 1.93, 9.52),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12
    24: (0.0, 2.82395e-06, -1.39423e-05, -7.46597e-09, 4.66924e-09, -9.43023e-10, 8.52883e-11, 0.0, -3.01113e-13, 0.0, 7.89726e-16),
    30: (-5.07198, 0.0, 1.21006e-06, 0.0, -1.28223e-09, 0.0, 9.84531e-12, 0.0, -3.16405e-14, 0.0, 4.05911e-17),
}  # fmt: skip


def rows(d14, d24, d29, d34):
    """Surfaces 1 to 53: radius (0 is flat), thickness, index."""
    return [
        (202.323, 3.0, 1.755),  # 1
        (142.859, 3.45, None),
        (166.01, 14.07, 1.43387),
        (-536.333, 0.47, None),
        (-2160.193, 3.0, 1.755),  # 5
        (147.354, 1.27, None),
        (141.652, 13.07, 1.43387),
        (-5023.156, 12.85, None),
        (177.654, 9.27, 1.43387),
        (1497.524, 0.2, None),  # 10
        (160.006, 11.72, 1.43387),
        (-1832.268, 0.5, None),
        (112.106, 7.5, 1.43387),
        (182.774, d14, None),
        (253.534, 1.4, 1.6993),  # 15
        (31.656, 2.42, None),
        (47.123, 10.62, 1.6131),
        (-32.822, 1.3, 1.59522),
        (25.133, 4.36, None),
        (63.199, 1.3, 1.63858),  # 20
        (33.589, 5.97, 1.673),
        (-81.115, 2.62, None),
        (-30.696, 1.2, 1.59522),
        (110.844, d24, None),
        (375.463, 1.0, 1.6993),  # 25
        (21.833, 3.95, 1.74951),
        (111.123, 2.67, None),
        (-40.643, 1.0, 1.59522),
        (270.808, d29, None),
        (62.47, 5.68, 1.59522),  # 30
        (-128.831, 0.2, None),
        (66.597, 7.34, 1.43875),
        (-34.439, 1.3, 1.64),
        (-126.161, d34, None),
        (0.0, 0.3, None),  # 35
        (162.463, 3.46, 1.48749),
        (-128.728, 0.16, None),
        (47.733, 1.5, 1.497),
        (25.156, 33.95, None),
        (21.424, 7.62, 1.43875),  # 40
        (-58.819, 0.2, None),
        (41.577, 6.46, 1.43875),
        (-23.735, 1.2, 1.6516),
        (16.012, 2.0, None),
        (20.767, 4.09, 1.497),  # 45
        (-38.679, 1.2, 2.001),
        (43.17, 9.14, None),
        (62.713, 4.87, 1.80518),
        (-39.952, 1.2, 1.8592),
        (-61.291, 4.87, None),  # 50
        (0.0, 33.0, 1.60859),
        (0.0, 13.2, 1.5168),
        (0.0, 7.39, None),  # 53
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
