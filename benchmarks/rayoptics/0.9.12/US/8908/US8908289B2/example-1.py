"""Miniature camera lens, 5 elements, 4.172 mm, f/1.71. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (-0.8178918, 0.0, 0.003314457, 0.0, -0.00090478, 0.0, 0.0001107746, 0.0, -3.631103e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (-1.00843342, 0.0, 0.003015546, 0.0, -0.0005559998, 0.0, 7.066883e-05, 0.0, -4.457105e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-0.1951005, -0.009325674, 0.01178508, -0.01226436, 0.0002876158, 0.002804896, -0.01167997, 0.00065149, 0.01567743, -0.0008306755, -0.01099378, -6.678945e-05, 0.003663655, 0.0001973703, -0.0007234609),
    4: (-19.51941, -0.01373735, 0.006281687, -0.01939076, -0.006412338, 0.001029328, 0.001997997, 0.0004541919, -0.001199506, 0.0008648156, -0.0001286812, -0.001313256, -0.001276691, 0.001366674, 0.0),
    6: (-0.92339824, 0.0, -0.05062983, 0.0, 0.0428416, 0.0, -0.01508137, 0.0, 0.01188782, 0.0, 0.003288304, 0.0, 0.002695346, 0.0, -0.006851868),
    7: (-1.08183783, 0.0, -0.1102399, 0.0, 0.1502402, 0.0, -0.1091055, 0.0, 0.070111, 0.0, -0.02471289, 0.0, 0.007049701, 0.0, -0.001628896),
    8: (-0.6859939, 0.0, -0.156329, 0.0, 0.05221782, 0.0, -0.01725711, 0.0, 0.003001579, 0.0, -9.451758e-06, 0.0, -9.238682e-05, 0.0, 8.801745e-06),
    9: (-0.98896131, 0.0, -0.08846079, 0.0, 0.01033236, 0.0, 0.0009920572, 0.0, -0.0003905443, 0.0, -0.0004424448, 0.0, 0.0001715627, 0.0, -2.032264e-05),
    10: (-13.72081, 0.0, -0.03554031, 0.0, 0.008590415, 0.0, 0.0006183899, 0.0, -0.0003441543, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (-9.008005, 0.0, -0.02285202, 0.0, -0.001330516, 0.0, 0.00193455, 0.0, -0.0002240361, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-20.1962, 0.5, 1.9),  # 1
    (-25.9839, 0.2, None),
    (1.7653, 1.117, 1.4714),
    (245.3966, 0.213, None),
    (0.0, 0.484, None),  # 5
    (-1.9706, 0.655, 1.6318),
    (-3.1984, 0.403, None),
    (1.4948, 0.491, 1.5311),
    (1.6045, 0.55, None),
    (2.2618, 0.495, 1.5311),  # 10
    (1.7908, 0.5, None),
    (0.0, 0.15, 1.5168),
    (0.0, 0.234, None),  # 13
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
