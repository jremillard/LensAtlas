"""Zoom lens, 7 elements, 6.44 to 18.35 mm, f/2.88 to 5.27. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.32  # no value depends on it

POSITIONS = {  # d4, d12, d18
    1: (16.1, 5.74, 0.484798),
    2: (7.19, 9.78, 0.502689),
    3: (1.9, 16.68, 0.462383),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -0.00018905, -6.3356e-06, 5.48211e-07, -1.24422e-08, 9.66414e-11),
    2: (0.0, -0.000690989, -2.27591e-05, 9.80775e-07, -1.60974e-08, -2.94067e-10),
    7: (0.0, 2.51158e-05, -1.02262e-05, 9.35076e-08, 0.0, 0.0),
    8: (0.0, 0.000617417, -1.06365e-05, 6.94253e-07, 0.0, 0.0),
    13: (0.0, -0.00948491, 0.000379894, -1.24162e-05, 0.0, 0.0),
    14: (0.0, -0.00935721, 0.000415636, -9.30074e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d12, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (113.121, 1.45, 1.80139),  # 1
        (6.038, 2.27, None),
        (11.799, 1.72, 1.94595),
        (19.351, d4, None),
        (8.335, 1.41, 1.497),  # 5
        (-35.112, 0.54, None),
        (5.883, 1.36, 1.5225),
        (11.725, 1.88, None),
        (12.132, 0.61, 2.0017),
        (5.079, 2.92, None),  # 10
        (9.311, 1.29, 1.5927),
        (-58.051, d12, None),
        (-19.713, 1.06, 1.5247),
        (-80.766, 0.3, None),
        (0.0, 0.64, 1.54892),  # 15
        (0.0, 0.64, None),
        (0.0, 0.64, 1.5168),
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
