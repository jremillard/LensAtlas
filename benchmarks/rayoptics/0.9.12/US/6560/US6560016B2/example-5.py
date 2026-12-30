"""Zoom lens for television cameras, 25 elements, 8.5 to 127.5 mm, f/1.7 to 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 22
EPD = 0.43  # no value depends on it

POSITIONS = {  # d10, d18, d21, d50
    1: (1.32, 51.65, 4.5, 6.486597),
    2: (41.58, 7.31, 8.58, 6.486817),
    3: (50.12, 5.67, 1.68, 6.485235),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (-0.0323637, 3.21318e-06, -3.97113e-09, -1.48889e-11, 3.06352e-14),
    18: (-0.0366073, -1.07011e-07, 9.22594e-09, -1.68952e-10, 4.38262e-13),
}  # fmt: skip


def rows(d10, d18, d21, d50):
    """Surfaces 1 to 50: radius (0 is flat), thickness, index."""
    return [
        (-251.088, 2.0, 1.81265),  # 1
        (157.249, 7.22, None),
        (234.983, 10.06, 1.43985),
        (-158.211, 7.14, None),
        (162.538, 8.51, 1.49845),  # 5
        (-316.01, 0.2, None),
        (108.347, 7.3, 1.62286),
        (2254.334, 0.2, None),
        (61.427, 6.65, 1.62286),
        (128.524, d10, None),  # 10
        (78.912, 0.8, 1.83945),
        (15.768, 7.79, None),
        (-41.835, 0.8, 1.77621),
        (60.569, 1.99, None),
        (33.469, 5.53, 1.85501),  # 15
        (-41.646, 1.17, None),
        (-28.573, 0.8, 1.77621),
        (133.163, d18, None),
        (-27.765, 0.8, 1.77621),
        (41.769, 2.81, 1.85501),  # 20
        (-859.593, d21, None),
        (0.0, 2.19, None),
        (-165.0, 4.92, 1.51976),
        (-29.358, 0.1, None),
        (-79.596, 2.95, 1.51825),  # 25
        (-42.007, 0.1, None),
        (456.979, 6.14, 1.48915),
        (-29.188, 1.1, 1.81264),
        (-63.575, 0.1, None),
        (62.907, 3.66, 1.62033),  # 30
        (-135.146, 3.0, None),
        (-133.657, 1.1, 1.85649),
        (64.757, 0.1, None),
        (38.411, 6.01, 1.81643),
        (-107.898, 0.39, None),  # 35
        (-87.511, 1.0, 1.92859),
        (66.523, 33.6, None),
        (60.55, 5.65, 1.62286),
        (-42.888, 0.56, None),
        (-42.752, 1.1, 1.83932),  # 40
        (47.194, 6.41, 1.48915),
        (-37.624, 0.1, None),
        (469.01, 4.97, 1.51825),
        (-30.778, 1.1, 1.88815),
        (-83.016, 0.1, None),  # 45
        (52.007, 3.74, 1.51976),
        (-241.226, 4.5, None),
        (0.0, 30.0, 1.60718),
        (0.0, 16.2, 1.51825),
        (0.0, d50, None),  # 50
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
