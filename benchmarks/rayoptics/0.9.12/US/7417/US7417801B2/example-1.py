"""Zoom lens, 11 elements, 5.87 to 58.51 mm, f/3.5 to 5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.29  # no value depends on it

POSITIONS = {  # d4, d10, d18, d22, d24
    1: (0.7, 15.349, 4.514, 6.19, 1.042463),
    2: (9.66, 4.613, 12.961, 8.06, 1.051709),
    3: (21.061, 0.7, 21.317, 1.2, 1.09052),
}

ASPHERES = {  # surface: K, A4, A6, A8
    17: (0.0, 0.0014093928, 6.4270308e-05, -1.1160052e-06),
    18: (0.0, 0.0022759025, 9.1030103e-05, 1.0497633e-06),
    19: (0.0, -0.0003787771, 6.2957213e-05, -2.4910678e-06),
    20: (0.0, -0.000308036, 2.1335756e-05, -1.1483528e-06),
    22: (0.0, 0.00022689272, 1.2150381e-05, -4.4842741e-09),
}  # fmt: skip


def rows(d4, d10, d18, d22, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (23.251, 0.8, 1.84666),  # 1
        (14.228, 0.67, None),
        (14.872, 2.94, 1.7725),
        (193.405, d4, None),
        (21.828, 0.8, 1.883),  # 5
        (4.925, 2.67, None),
        (-15.711, 0.8, 1.883),
        (33.544, 0.1, None),
        (12.22, 1.6, 1.92286),
        (-702.237, d10, None),  # 10
        (0.0, 1.0, None),
        (9.599, 1.47, 1.78472),
        (37.199, 0.1, None),
        (10.889, 1.8, 1.8042),
        (-10.0, 0.7, 1.84666),  # 15
        (11.144, 1.11, None),
        (26.135, 1.24, 1.53048),
        (1361.47, d18, None),
        (-8.592, 1.27, 1.6028),
        (-52.495, 0.1, None),  # 20
        (19.398, 2.71, 1.53048),
        (-9.439, d22, None),
        (0.0, 1.36, 1.5168),
        (0.0, d24, None),  # 24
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
