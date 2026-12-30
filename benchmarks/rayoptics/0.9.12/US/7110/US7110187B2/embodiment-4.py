"""Zoom lens, 7 elements, 6.12 to 29.4 mm, f/2.5 to 5.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.31  # no value depends on it

POSITIONS = {  # d4, d12, d14, d18
    1: (24.42, 4.28, 1.55, 1.00546),
    2: (5.59, 12.19, 4.47, 1.009405),
    3: (1.0, 28.18, 5.2, 1.005611),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.00013281, -8.9083e-07, -2.2591e-09, 0.0),
    2: (-0.21, -1.0273e-05, 1.3895e-06, -7.8538e-08, -2.6185e-10),
    6: (-14.9562, 0.00049678, -2.4302e-05, 7.3888e-07, -3.1054e-08),
    7: (-0.1019, -0.00011737, -7.409e-06, 1.9176e-07, -2.0363e-08),
    13: (0.0, -0.001169, 0.00010228, -4.059e-06, 7.2366e-08),
    14: (0.0, -0.001786, 0.00015734, -6.355e-06, 1.1393e-07),
}  # fmt: skip


def rows(d4, d12, d14, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (-71.7842, 1.1, 1.77377),  # 1
        (7.5287, 2.5, None),
        (12.9107, 2.3003, 1.84666),
        (32.32, d4, None),
        (0.0, 0.8, None),  # 5
        (14.4642, 1.9406, 1.58913),
        (-35.0373, 0.1, None),
        (8.3746, 3.5696, 1.6968),
        (-11.4282, 1.8, 1.801),
        (5.4359, 1.2, None),  # 10
        (13.3804, 2.6, 1.72916),
        (65.7185, d12, None),
        (15.132, 2.6492, 1.48749),
        (289.169, d14, None),
        (0.0, 0.95, 1.54771),  # 15
        (0.0, 0.6, None),
        (0.0, 0.5, 1.51633),
        (0.0, d18, None),  # 18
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
