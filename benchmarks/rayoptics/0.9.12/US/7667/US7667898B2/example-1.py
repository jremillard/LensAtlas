"""Zoom projection lens, 10 elements, 10.5 to 15.75 mm, f/1.7 to 1.93. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.52  # no value depends on it

POSITIONS = {  # d9, d11, d17
    1: (29.54, 13.63, 2.0),
    2: (13.94, 14.97, 8.09),
    3: (2.04, 15.77, 15.23),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 2.40494e-05, -6.59334e-08, 1.4103e-10, 0.0, 0.0),
    4: (-0.25, 1.82953e-05, -1.34766e-07, 9.16696e-11, 9.86582e-13, -2.90147e-15),
    15: (0.0, 2.01135e-05, 5.09953e-08, 7.01795e-11, 0.0, 0.0),
}  # fmt: skip


def rows(d9, d11, d17):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (40.0534, 2.5, 1.84666),  # 1
        (21.5737, 3.73, None),
        (27.9932, 3.5, 1.525),
        (17.4959, 12.05, None),
        (-84.8693, 5.0, 1.80518),  # 5
        (-36.5323, 1.4, 1.7725),
        (38.4181, 7.73, None),
        (58.1366, 4.2, 1.72825),
        (-141.5899, d9, None),
        (43.7732, 2.83, 1.80611),  # 10
        (-1599.2561, d11, None),
        (0.0, 11.25, None),
        (-19.8628, 1.54, 1.72825),
        (42.2431, 5.5, 1.58913),
        (-32.9038, 1.55, None),  # 15
        (107.2589, 7.0, 1.497),
        (-20.598, d17, None),
        (38.908, 3.92, 1.497),
        (-1000.0, 5.0, None),
        (0.0, 27.6, 1.5168),  # 20
        (0.0, 3.0, None),  # 21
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
