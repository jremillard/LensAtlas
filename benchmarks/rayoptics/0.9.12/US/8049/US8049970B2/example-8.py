"""Zoom lens, 8 elements, 6.61 to 31.79 mm, f/3.86 to 6.02. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.33  # no value depends on it

POSITIONS = {  # d4, d8, d14, d16
    1: (0.99, 12.0, 4.59, 3.48),
    2: (6.71, 6.59, 9.66, 3.09),
    3: (12.32, 1.53, 13.87, 3.26),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.089, 0.000784324, -2.58647e-05, 4.69773e-07, -3.86741e-09),
    6: (-0.296, 0.000461731, 1.27444e-05, -1.82774e-06, 1.38991e-08),
    10: (-0.166, -0.000427647, 5.55642e-05, 2.56242e-07, 8.50934e-07),
    11: (0.0, 0.00104412, 7.86314e-05, 1.87805e-06, 1.26639e-06),
    15: (-1.49, 5.63156e-05, 6.88079e-06, -2.59002e-07, 4.35421e-09),
}  # fmt: skip


def rows(d4, d8, d14, d16):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (18.475, 0.8, 1.84666),  # 1
        (12.659, 0.32, None),
        (13.341, 3.0, 1.72916),
        (371.472, d4, None),
        (-27.809, 1.04, 1.883),  # 5
        (5.1, 1.59, None),
        (8.182, 2.16, 1.92286),
        (17.957, d8, None),
        (0.0, 0.1, None),
        (5.153, 2.14, 1.58313),  # 10
        (-14.137, 0.1, None),
        (13.221, 1.41, 1.6968),
        (-13.221, 0.84, 1.68893),
        (4.132, d14, None),
        (12.698, 2.41, 1.52542),  # 15
        (-41.598, d16, None),
        (0.0, 0.5, 1.54771),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.5, None),  # 20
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
