"""Projection zoom lens, 18 elements, 36.97 to 51.76 mm, f/2.36 to 2.81. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d12, d14, d16, d20, d28, d34
    1: (10.44, 60.34, 87.99, 25.24, 25.45, 0.8, 20.74),
    2: (10.44, 51.56, 20.13, 49.46, 29.72, 16.57, 53.12),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (-0.922, 3.4318e-07, -3.42135e-11, -1.99977e-15, -5.61782e-19, 2.58965e-22, -6.22135e-26, 3.89558e-30),
    4: (-0.482, 2.22953e-07, -9.09683e-11, 3.44928e-14, -2.86408e-17, 8.87723e-21, -1.40945e-24, 9.21829e-29),
}  # fmt: skip


def rows(d4, d12, d14, d16, d20, d28, d34):
    """Surfaces 1 to 38: radius (0 is flat), thickness, index."""
    return [
        (348.903, 9.831, 1.51633),  # 1
        (824.405, 0.3, None),
        (115.496, 5.0, 1.53116),
        (77.261, d4, None),
        (95.179, 4.0, 1.84666),  # 5
        (50.328, 23.665, None),
        (243.429, 3.5, 1.497),
        (66.732, 21.269, None),
        (-112.297, 3.406, 1.497),
        (122.34, 0.3, None),  # 10
        (97.275, 15.718, 1.51633),
        (-1587.133, d12, None),
        (1045.186, 9.462, 1.84666),
        (-266.623, d14, None),
        (114.13, 6.654, 1.72342),  # 15
        (193.518, d16, None),
        (107.363, 11.867, 1.48749),
        (-2063.836, 9.461, None),
        (102.099, 2.0, 1.437),
        (60.41, d20, None),  # 20
        (-61.405, 2.6, 1.90366),
        (497.281, 0.553, None),
        (191.826, 12.598, 1.8061),
        (-81.723, 0.3, None),
        (576.709, 12.884, 1.497),  # 25
        (-60.667, 2.348, None),
        (-55.506, 2.0, 1.8061),
        (-90.596, d28, None),
        (149.435, 15.037, 1.437),
        (-75.273, 0.705, None),  # 30
        (-80.93, 2.8, 1.8061),
        (93.487, 1.707, None),
        (101.035, 15.272, 1.437),
        (-116.868, d34, None),
        (229.335, 8.8, 1.80809),  # 35
        (-334.289, 10.0, None),
        (0.0, 80.0, 1.5168),
        (0.0, 22.673, None),  # 38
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
print(json.dumps(out))
