"""Zoom lens, 5 elements, 6.59 to 18.64 mm, f/2.94 to 4.61. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 435.8  # nm
STOP = 4
EPD = 0.33  # no value depends on it

POSITIONS = {  # d3, d7, d9, d11
    1: (13.47, 8.15, 0.92, 0.997514),
    2: (3.52, 8.91, 4.79, 0.997771),
    3: (0.89, 11.7, 6.64, 0.991091),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.38931, 0.000437755, 1.92683e-06, 6.33555e-09),
    2: (-3.79455, 0.000326079, -1.97275e-06, 0.0),
    3: (-0.26761, 0.00016469, 4.35733e-06, 0.0),
    5: (0.0180938, 1.20823e-05, 2.40546e-05, 0.0),
    6: (-2.46679, -0.00336766, 0.000318762, 0.0),
    7: (1.69997, 0.00140072, 0.000256727, 0.0),
    8: (0.0, 8.51454e-05, 3.35662e-07, 0.0),
}  # fmt: skip


def rows(d3, d7, d9, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (-9.362, 0.6, 1.48749),  # 1
        (13.69, 0.35, 1.69591),
        (20.719, d3, None),
        (0.0, 0.15, None),
        (5.061, 2.5, 1.762),  # 5
        (-2.375, 0.5, 1.69895),
        (7.763, d7, None),
        (10.445, 1.4, 1.7725),
        (16.994, d9, None),
        (0.0, 1.0, 1.51633),  # 10
        (0.0, d11, None),  # 11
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
