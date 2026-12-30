"""Zoom lens, 31 elements, 7.2 to 133.2 mm, f/1.54 to 1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 37
EPD = 0.36  # no value depends on it

POSITIONS = {  # d17, d26, d36, d56
    1: (5.21, 148.88, 2.15, 9.983514),
    2: (75.21, 60.03, 21.0, 9.984903),
    3: (100.79, 6.03, 49.42, 10.007049),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    28: (0.0, 2.229e-07, 9.266e-12, 1.225e-14, -8.232e-18),
}  # fmt: skip


def rows(d17, d26, d36, d56):
    """Surfaces 1 to 56: radius (0 is flat), thickness, index."""
    return [
        (232.738, 4.7, 1.77621),  # 1
        (96.398, 37.47, None),
        (-168.636, 4.5, 1.77621),
        (2271.325, 0.15, None),
        (234.75, 8.43, 1.72311),  # 5
        (437.951, 9.17, None),
        (-2187.084, 13.69, 1.49845),
        (-176.728, 0.2, None),
        (-1581.981, 4.4, 1.81265),
        (267.458, 14.58, 1.49845),  # 10
        (-330.891, 33.17, None),
        (645.994, 18.25, 1.49845),
        (-165.983, 0.15, None),
        (202.075, 12.82, 1.49845),
        (-3354.399, 0.15, None),  # 15
        (125.391, 10.01, 1.62286),
        (243.904, d17, None),
        (83.754, 1.5, 1.88815),
        (44.623, 6.51, None),
        (-207.637, 1.5, 1.77621),  # 20
        (132.315, 6.21, None),
        (-55.667, 1.5, 1.77621),
        (-241.746, 8.01, 1.81643),
        (-38.383, 0.66, None),
        (-36.41, 1.5, 1.82017),  # 25
        (-296.245, d26, None),
        (-89799.644, 5.49, 1.50014),
        (-108.536, 0.2, None),
        (164.107, 2.5, 1.65223),
        (65.272, 11.58, 1.59143),  # 30
        (-150.898, 0.2, None),
        (199.555, 8.2, 1.60548),
        (-107.219, 2.5, 1.85501),
        (-252.208, 0.2, None),
        (169.641, 5.94, 1.48915),  # 35
        (-330.997, d36, None),
        (0.0, 3.58, None),
        (-50.045, 1.5, 1.73234),
        (29.561, 4.0, 1.85504),
        (74.895, 6.0, None),  # 40
        (-36.483, 1.8, 1.75844),
        (-171.63, 6.02, 1.73429),
        (-35.795, 22.5, None),
        (-7507.517, 1.8, 1.75844),
        (30.961, 11.52, 1.55098),  # 45
        (-48.5, 0.2, None),
        (108.427, 1.8, 1.83932),
        (32.468, 7.84, 1.48915),
        (-158.725, 0.2, None),
        (163.781, 7.68, 1.49845),  # 50
        (-34.406, 1.8, 1.81264),
        (-222.938, 0.5, None),
        (82.508, 8.68, 1.48915),
        (-38.713, 5.0, None),
        (0.0, 50.0, 1.51825),  # 55
        (0.0, d56, None),  # 56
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
