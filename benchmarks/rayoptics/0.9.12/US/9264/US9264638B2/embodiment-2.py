"""Zoom lens, 27 elements, 15 to 75 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 29
EPD = 0.75  # no value depends on it

POSITIONS = {  # d18, d25, d28
    1: (0.99, 32.46, 2.7),
    2: (21.34, 9.59, 5.23),
    3: (32.89, 1.98, 1.28),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (1.16599, 2.14949e-07, 0.0, 1.50332e-14),
    9: (-9.49193, 5.68085e-07, 2.51185e-10, 5.19688e-14),
    19: (-437.435, 1.00143e-05, -1.61464e-08, 2.99969e-11),
}  # fmt: skip


def rows(d18, d25, d28):
    """Surfaces 1 to 48: radius (0 is flat), thickness, index."""
    return [
        (86.96069, 2.8, 1.772499),  # 1
        (37.19554, 28.65314, None),
        (287.18991, 2.2, 1.772499),
        (82.96532, 9.79457, None),
        (233.30951, 2.2, 1.772499),  # 5
        (49.32285, 9.90654, 1.92286),
        (122.07948, 4.11145, None),
        (174.57379, 7.40358, 1.496999),
        (-162.88781, 10.55549, None),
        (219.2256, 11.10101, 1.618),  # 10
        (-70.29224, 0.51997, None),
        (-90.66362, 2.0, 1.805181),
        (77.98219, 9.18481, 1.496999),
        (-228.82556, 0.21692, None),
        (229.51464, 10.0, 1.59522),  # 15
        (-68.94195, 0.2, None),
        (57.54531, 5.56934, 1.73),
        (174.0661, d18, None),
        (222.99988, 1.3, 1.772499),
        (22.07423, 8.73811, None),  # 20
        (-46.00024, 0.9, 1.772499),
        (26.1424, 4.04203, 1.84666),
        (-96.70044, 2.91044, None),
        (-20.39226, 0.9, 1.800999),
        (-29.0264, d25, None),  # 25
        (-33.53567, 0.9, 1.729157),
        (62.00299, 2.73134, 1.84666),
        (5426.9512, d28, None),
        (0.0, 1.04258, None),
        (144.60763, 5.80564, 1.834807),  # 30
        (-40.31316, 0.2, None),
        (140.0133, 2.90947, 1.570989),
        (-127.51474, 0.2, None),
        (62.82013, 7.44444, 1.496999),
        (-31.93064, 1.2, 2.00069),  # 35
        (1097.65571, 0.2, None),
        (27.3332, 3.43062, 1.531717),
        (42.83669, 17.98679, None),
        (-77.2542, 4.44564, 1.48749),
        (-51.9366, 20.78154, None),  # 40
        (72.70183, 7.72582, 1.48749),
        (-18.39119, 0.85, 1.95375),
        (-145.10189, 2.6102, None),
        (837.85153, 6.19253, 2.10205),
        (-37.66305, 0.85, 2.00069),  # 45
        (136.96902, 0.19086, None),
        (42.04543, 7.61002, 1.48749),
        (-61.55333, 33.54, None),  # 48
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
