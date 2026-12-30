"""Zoom lens, 26 elements, 6.7 to 180.9 mm, f/1.5 to 2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.1  # nm
STOP = 32
EPD = 0.34  # no value depends on it

POSITIONS = {  # d19, d28, d31, d50
    1: (4.44, 147.15, 12.0, 10.99209),
    2: (68.81, 76.53, 18.24, 10.99487),
    3: (108.06, 32.76, 22.77, 10.99488),
    4: (141.58, 6.65, 15.36, 10.98855),
    5: (149.42, 12.72, 1.45, 10.97837),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.4875, 8.957e-09, -1.42e-12, -1.536e-16, 1.1e-20),
    18: (-0.4057, -1.198e-09, -6.386e-13, 3.312e-17, -1.132e-20),
}  # fmt: skip


def rows(d19, d28, d31, d50):
    """Surfaces 1 to 50: radius (0 is flat), thickness, index."""
    return [
        (663.281, 4.7, 1.69979),  # 1
        (109.78, 43.84, None),
        (-240.845, 4.5, 1.69979),
        (394.227, 0.15, None),
        (222.519, 14.73, 1.81265),  # 5
        (1224.516, 4.77, None),
        (78734.617, 15.19, 1.62286),
        (-245.508, 0.2, None),
        (-798.729, 4.4, 1.81265),
        (814.478, 14.62, 1.48915),  # 10
        (-380.518, 31.8, None),
        (319.862, 4.4, 1.76168),
        (136.167, 0.08, None),
        (136.502, 27.95, 1.48915),
        (-829.173, 0.15, None),  # 15
        (187.1, 26.39, 1.48915),
        (-340.012, 0.15, None),
        (149.728, 11.31, 1.62286),
        (309.436, d19, None),
        (55.817, 1.9, 1.88815),  # 20
        (23.976, 13.49, None),
        (-125.074, 9.67, 1.76859),
        (-27.416, 1.9, 1.73234),
        (110.574, 0.15, None),
        (38.814, 6.83, 1.5343),  # 25
        (146.457, 2.84, None),
        (-283.651, 1.9, 1.88815),
        (527.127, d28, None),
        (-56.338, 1.6, 1.76076),
        (66.745, 3.51, 1.85501),  # 30
        (1701.093, d31, None),
        (0.0, 1.5, None),
        (2349.341, 5.29, 1.64268),
        (-83.56, 0.2, None),
        (79.207, 11.74, 1.48915),  # 35
        (-47.057, 1.7, 1.79012),
        (-239.977, 48.61, None),
        (102.005, 10.13, 1.50349),
        (-78.848, 0.2, None),
        (76.25, 10.37, 1.49845),  # 40
        (-69.301, 1.8, 1.73234),
        (-908.892, 0.2, None),
        (60.797, 8.66, 1.50349),
        (-73.962, 1.0, 1.69417),
        (28.331, 3.92, None),  # 45
        (29.192, 7.02, 1.6734),
        (117.991, 5.0, None),
        (0.0, 30.0, 1.60718),
        (0.0, 17.4, 1.51825),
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
print(json.dumps(out))
