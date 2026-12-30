"""Zoom lens, 31 elements, 7 to 196 mm, f/1.6 to 2.55. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 37
EPD = 0.35  # no value depends on it

POSITIONS = {  # d17, d26, d36, d56
    1: (6.39, 180.28, 2.15, 9.987646),
    2: (101.39, 68.14, 19.29, 9.996602),
    3: (135.57, 3.21, 50.05, 10.028158),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    28: (0.0, 2.228e-07, -3.992e-11, 9.229e-14, -3.296e-17),
}  # fmt: skip


def rows(d17, d26, d36, d56):
    """Surfaces 1 to 56: radius (0 is flat), thickness, index."""
    return [
        (381.9, 4.7, 1.77621),  # 1
        (108.52, 37.22, None),
        (-182.503, 4.5, 1.77621),
        (-2189.115, 0.15, None),
        (273.408, 9.01, 1.72311),  # 5
        (561.565, 10.31, None),
        (-722.154, 12.9, 1.49845),
        (-180.345, 0.2, None),
        (-3776.668, 4.4, 1.81265),
        (320.179, 14.79, 1.49845),  # 10
        (-378.583, 37.7, None),
        (972.561, 19.47, 1.4572),
        (-170.53, 0.15, None),
        (266.396, 14.12, 1.43496),
        (-843.405, 0.15, None),  # 15
        (138.838, 10.84, 1.62286),
        (276.164, d17, None),
        (83.608, 1.5, 1.88815),
        (45.672, 6.75, None),
        (-151.723, 1.5, 1.77621),  # 20
        (130.863, 6.94, None),
        (-52.465, 1.5, 1.77621),
        (-192.56, 7.46, 1.85501),
        (-40.008, 0.68, None),
        (-37.738, 1.5, 1.77621),  # 25
        (-296.245, d26, None),
        (-498.813, 6.49, 1.50014),
        (-88.822, 0.2, None),
        (163.787, 2.5, 1.65223),
        (69.537, 13.49, 1.60548),  # 30
        (-168.509, 0.2, None),
        (177.75, 10.38, 1.60548),
        (-102.114, 2.5, 1.85504),
        (-224.026, 0.2, None),
        (154.654, 6.59, 1.48915),  # 35
        (-362.351, d36, None),
        (0.0, 3.6, None),
        (-57.131, 1.5, 1.73234),
        (45.343, 4.38, 1.85504),
        (85.53, 9.88, None),  # 40
        (-40.17, 1.8, 1.75844),
        (100.382, 9.27, 1.73429),
        (-37.879, 22.5, None),
        (-183.382, 1.8, 1.77621),
        (35.21, 10.16, 1.51976),  # 45
        (-44.22, 0.2, None),
        (160.916, 1.8, 1.83932),
        (33.61, 7.81, 1.48915),
        (-137.353, 0.2, None),
        (312.53, 7.61, 1.49845),  # 50
        (-31.52, 1.8, 1.81264),
        (-103.844, 0.5, None),
        (84.714, 7.79, 1.48915),
        (-40.244, 5.0, None),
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
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
