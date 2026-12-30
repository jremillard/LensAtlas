"""Zoom lens, 7 elements, 22.6 to 58 mm, f/6.2 to 7.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d14
    1: (6.33, 5.073306),
    2: (0.35, 36.17764),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.91578, -1.91757e-05, 1.28614e-07, -1.10816e-08, 8.72131e-11),
    4: (-0.0289, 0.0, -2.18283e-07, -9.98124e-09, -2.90363e-10),
    5: (-0.0671, 0.000327183, 4.54893e-06, -7.21002e-08, -1.24349e-09),
    6: (-0.31232, 0.000384013, 8.23351e-06, -7.32471e-08, 8.61178e-10),
    8: (1.79275, -3.75961e-05, -2.16012e-06, -3.7021e-08, -1.92628e-10),
    9: (2.05453, 0.000495951, 2.29732e-07, 5.7217e-09, -6.59658e-10),
    10: (6.33984, 0.00037142, 1.80256e-06, -5.37309e-08, 5.85641e-10),
}  # fmt: skip


def rows(d8, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (-11.919, 1.57, 1.84665),  # 1
        (-17.788, 0.1, None),
        (16.735, 2.34, 1.58913),
        (38.632, 2.43, None),
        (141.545, 1.5, 1.58913),  # 5
        (-39.443, 0.65, None),
        (28.486, 2.58, 1.48749),
        (-18.651, d8, None),
        (-18.932, 1.6, 1.49023),
        (-19.003, 0.1, None),  # 10
        (-88.547, 1.2, 1.84665),
        (-51.749, 3.31, None),
        (-7.316, 0.95, 1.80236),
        (-27.186, d14, None),  # 14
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
print(json.dumps(out))
