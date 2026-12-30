"""Zoom lens, 23 elements, 9 to 136.18 mm, f/1.8 to 2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.1  # nm
STOP = 22
EPD = 0.45  # no value depends on it

POSITIONS = {  # d8, d15, d18, d21, d41
    1: (2.72, 0.52, 45.5, 2.9, 4.666667),
    2: (20.02, 6.28, 22.01, 3.34, 4.655809),
    3: (33.22, 7.62, 7.13, 3.68, 4.657644),
    4: (43.52, 3.34, 1.13, 3.65, 4.660691),
    5: (45.92, 0.19, 2.87, 2.66, 4.655577),
}

ASPHERES = {  # surface: K, A6, A8
    16: (0.0, 2.27238e-08, -1.18863e-10),
}  # fmt: skip


def rows(d8, d15, d18, d21, d41):
    """Surfaces 1 to 41: radius (0 is flat), thickness, index."""
    return [
        (718.571, 2.3, 1.81265),  # 1
        (93.662, 1.64, None),
        (119.778, 10.34, 1.49845),
        (-189.152, 0.2, None),
        (75.511, 8.66, 1.48915),  # 5
        (-2302.562, 0.2, None),
        (54.127, 6.76, 1.69979),
        (148.099, d8, None),
        (44.033, 0.8, 1.82017),
        (13.189, 3.39, None),  # 10
        (-116.644, 0.8, 1.77621),
        (38.83, 4.41, None),
        (-11.93, 0.8, 1.82017),
        (26.136, 3.56, 1.85501),
        (-31.285, d15, None),  # 15
        (132.562, 0.8, 1.83932),
        (38.945, 4.2, 1.48915),
        (-25.461, d18, None),
        (-28.57, 0.8, 1.79013),
        (29.821, 3.77, 1.85501),  # 20
        (168.121, d21, None),
        (0.0, 1.4, None),
        (-230.715, 4.28, 1.70557),
        (-35.004, 0.2, None),
        (35.88, 7.91, 1.48915),  # 25
        (-102.662, 0.2, None),
        (68.21, 9.63, 1.48915),
        (-30.979, 1.66, 1.83932),
        (-338.478, 15.69, None),
        (-36.438, 2.34, 1.48915),  # 30
        (-28.925, 0.2, None),
        (80.788, 1.4, 1.81077),
        (16.022, 8.64, 1.51977),
        (-147.309, 0.2, None),
        (47.545, 7.49, 1.52032),  # 35
        (-20.862, 1.4, 1.80401),
        (62.915, 0.3, None),
        (41.07, 9.02, 1.51977),
        (-24.916, 3.0, None),
        (0.0, 55.5, 1.51825),  # 40
        (0.0, d41, None),  # 41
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
                coefs=[0.0, 0.0, *terms],  # starts with r^2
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
print(json.dumps(out))
