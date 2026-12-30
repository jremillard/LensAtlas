"""Zoom lens, 7 elements, 7.53 to 21.6 mm, f/3.65 to 6.81. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.38  # no value depends on it

POSITIONS = {  # d6, d14, d18
    1: (12.3, 0.5, 0.4410836),
    2: (5.23, 4.36, 0.3122797),
    3: (1.3, 10.49, 0.1236439),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    8: (0.0, 0.000518684, 0.000152252, -2.55142e-05, 7.69051e-06, -1.34692e-06, 1.59174e-07, -7.72594e-09),
    9: (0.0, 0.00104124, 0.000305539, -8.93235e-05, 2.73637e-05, -4.77924e-06, 5.00281e-07, -2.15897e-08),
    13: (0.0, -0.00876392, 0.000688844, -0.000108332, 5.51689e-06, 0.0, 0.0, 0.0),
    14: (0.0, -0.00739172, 0.000809028, -0.000126342, 1.29557e-05, -8.77444e-07, 3.69356e-08, -6.616e-10),
}  # fmt: skip


def rows(d6, d14, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (16.477, 1.0, 1.72824),  # 1
        (5.352, 2.15, None),
        (-23.302, 1.0, 1.6453),
        (13.484, 0.11, None),
        (9.531, 2.17, 1.80517),  # 5
        (0.0, d6, None),
        (0.0, 0.3, None),
        (6.140784, 1.92, 1.49175),
        (-23.083711, 0.1, None),
        (21.0, 1.9, 1.50679),  # 10
        (-7.579, 3.01, 1.80517),
        (-74.662, 8.51, None),
        (-9.698561, 1.0, 1.58546),
        (-29.97097, d14, None),
        (0.0, 0.5, 1.51679),  # 15
        (0.0, 0.5, None),
        (0.0, 0.6, 1.51632),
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
