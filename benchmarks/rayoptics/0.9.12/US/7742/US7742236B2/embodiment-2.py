"""Zoom lens, 6 elements, 6.35 to 19.14 mm, f/2.86 to 5.09. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.32  # no value depends on it

POSITIONS = {  # d4, d10, d12
    1: (19.245, 4.26, 2.922),
    2: (6.555, 10.294, 2.309),
    3: (1.681, 15.738, 2.17),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -6.42621e-05, -1.55689e-06, -1.75209e-08, -5.96159e-09),
    4: (0.0, -0.000237013, 9.96187e-07, -2.90732e-07, -2.39427e-10),
    9: (0.0, -0.00352901, -0.000541464, 6.74261e-05, -4.9487e-06),
    10: (0.0, -0.000667733, -0.000367845, 6.78896e-05, -3.17563e-06),
    11: (0.0, 0.000798351, -6.52446e-05, 5.47636e-06, -1.66487e-07),
    12: (0.0, 0.00146386, -7.31221e-05, 5.57682e-06, -1.71755e-07),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.6, 1.618),  # 1
        (7.9837, 2.114, None),
        (12.533, 1.7, 1.583),
        (25.5333, d4, None),
        (0.0, -0.3, None),  # 5
        (5.4098, 2.8, 1.835),
        (-7.1239, 0.591, 1.72825),
        (6.2129, 0.6, None),
        (7.7755, 0.88, 1.5247),
        (6.8027, d10, None),  # 10
        (-530.4451, 1.65, 1.5247),
        (-9.328, d12, None),
        (0.0, 0.4, 1.45847),
        (0.0, 1.0, None),
        (0.0, 0.5, 1.56882),  # 15
        (0.0, 0.6, None),  # 16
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
