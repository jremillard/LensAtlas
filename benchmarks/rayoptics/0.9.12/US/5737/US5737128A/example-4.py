"""Zoom lens, 27 elements, 10 to 441.1 mm, f/1.8 to 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 30
EPD = 0.5  # no value depends on it

POSITIONS = {  # d12, d19, d29, d48
    1: (1.72, 176.93, 3.3, 8.252574),
    2: (43.72, 129.87, 8.36, 8.249661),
    3: (91.72, 67.75, 22.48, 8.25259),
    4: (115.22, 20.44, 46.29, 8.235762),
    5: (120.72, 0.87, 60.36, 8.223639),
}

ASPHERES = {  # surface: K, A8
    28: (0.0, 5.99704e-14),
}  # fmt: skip


def rows(d12, d19, d29, d48):
    """Surfaces 1 to 48: radius (0 is flat), thickness, index."""
    return [
        (258.31, 5.5, 1.83932),  # 1
        (147.47, 0.04, None),
        (145.655, 19.52, 1.43496),
        (1788.734, 11.37, None),
        (502.121, 11.81, 1.43496),  # 5
        (-540.542, 0.15, None),
        (-525.58, 5.0, 1.77621),
        (-4050.532, 0.3, None),
        (188.279, 18.58, 1.43496),
        (-779.77, 0.3, None),  # 10
        (144.762, 11.15, 1.49845),
        (333.208, d12, None),
        (337.087, 2.0, 1.82017),
        (54.313, 4.71, None),
        (-170.414, 1.8, 1.77621),  # 15
        (50.612, 6.91, None),
        (-66.371, 1.8, 1.82017),
        (45.577, 7.83, 1.93306),
        (-346.002, d19, None),
        (9753.85, 6.52, 1.49845),  # 20
        (-113.14, 0.3, None),
        (190.74, 2.5, 1.65223),
        (54.467, 13.62, 1.59143),
        (-152.092, 0.2, None),
        (118.516, 13.11, 1.62032),  # 25
        (-76.404, 2.5, 1.85501),
        (-155.554, 0.2, None),
        (89.671, 3.78, 1.48915),
        (168.002, d29, None),
        (0.0, 3.29, None),  # 30
        (-52.66, 1.8, 1.79013),
        (33.435, 4.19, 1.81265),
        (142.254, 6.15, None),
        (-44.772, 1.6, 1.73234),
        (30.867, 10.72, 1.59911),  # 35
        (-30.393, 24.0, None),
        (400.206, 5.96, 1.48915),
        (-31.694, 0.2, None),
        (-43.632, 2.2, 1.79013),
        (41.339, 6.15, 1.50349),  # 40
        (-49.159, 1.1, None),
        (1051.682, 6.15, 1.55099),
        (-29.627, 2.2, 1.81265),
        (-83.226, 0.2, None),
        (73.62, 4.26, 1.51977),  # 45
        (-74.825, 5.0, None),
        (0.0, 50.0, 1.51825),
        (0.0, d48, None),  # 48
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
                coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^2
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
