"""Zoom lens, 31 elements, 6.7 to 180.9 mm, f/1.5 to 2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.1  # nm
STOP = 39
EPD = 0.33  # no value depends on it

POSITIONS = {  # d19, d27, d38, d58
    1: (3.93, 173.49, 1.3, 12.50307),
    2: (56.6, 114.42, 7.7, 12.5028),
    3: (83.93, 80.44, 14.35, 12.50022),
    4: (108.93, 43.01, 26.78, 12.49818),
    5: (126.22, 4.46, 48.04, 12.48189),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (16850.0, 2.648e-08, -1.476e-12, 8.97e-17, -3.307e-21),
    18: (-0.1446, -7.463e-09, -2.043e-13, 1.709e-17, -3.753e-21),
}  # fmt: skip


def rows(d19, d27, d38, d58):
    """Surfaces 1 to 58: radius (0 is flat), thickness, index."""
    return [
        (17634.271, 4.7, 1.69979),  # 1
        (109.899, 46.92, None),
        (-201.325, 4.5, 1.69979),
        (1829.577, 0.15, None),
        (283.523, 12.64, 1.81265),  # 5
        (2167.464, 5.15, None),
        (-2805.896, 18.49, 1.48915),
        (-196.467, 0.2, None),
        (-1000.469, 4.4, 1.81265),
        (603.998, 16.55, 1.48915),  # 10
        (-307.782, 32.56, None),
        (315.156, 17.48, 1.48915),
        (-596.32, 0.15, None),
        (191.137, 4.4, 1.81265),
        (118.065, 0.39, None),  # 15
        (119.291, 35.44, 1.48915),
        (-534.926, 0.15, None),
        (200.94, 12.13, 1.62286),
        (826.607, d19, None),
        (129.425, 1.5, 1.88815),  # 20
        (64.71, 6.9, None),
        (-200.692, 1.5, 1.73234),
        (41.776, 10.46, 1.85501),
        (-106.134, 1.5, 1.73234),
        (86.715, 6.25, None),  # 25
        (-81.264, 1.5, 1.88815),
        (227.627, d27, None),
        (600.754, 6.75, 1.62286),
        (-114.148, 0.15, None),
        (117.668, 11.71, 1.48915),  # 30
        (-75.558, 0.09, None),
        (-76.874, 1.6, 1.81265),
        (-134.82, 0.15, None),
        (86.226, 1.6, 1.81265),
        (48.805, 10.3, 1.48915),  # 35
        (2324.271, 0.15, None),
        (94.551, 6.65, 1.62286),
        (-6865.358, d38, None),
        (0.0, 3.42, None),
        (-55.489, 1.5, 1.77621),  # 40
        (33.64, 6.93, 1.79191),
        (-62.728, 1.5, 1.77621),
        (53.743, 9.81, None),
        (-38.051, 18.63, 1.77621),
        (-40.615, 19.15, None),  # 45
        (445.076, 4.78, 1.62286),
        (-84.461, 0.2, None),
        (141.066, 1.5, 1.88815),
        (34.989, 7.73, 1.48915),
        (-209.124, 0.2, None),  # 50
        (131.584, 5.17, 1.48915),
        (-34.076, 1.5, 1.83932),
        (-129.004, 0.2, None),
        (116.338, 6.65, 1.48915),
        (-47.356, 5.0, None),  # 55
        (0.0, 30.0, 1.60718),
        (0.0, 17.4, 1.51825),
        (0.0, d58, None),  # 58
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
print(json.dumps(out))
