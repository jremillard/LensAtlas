"""Zoom lens, 8 elements, 36.502 to 102.011 mm, f/2.86 to 5.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d17
    1: (27.494, 7.046399),
    2: (10.798, 17.47031),
    3: (0.8, 34.90278),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (-2.826032, -1.59268e-05, -2.02221e-07, 1.71579e-10, -8.91756e-12),
    16: (-0.68231, -1.0267e-05, 3.80139e-08, -3.14282e-10, 9.29129e-13),
}  # fmt: skip


def rows(d4, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (-94.788, 0.8, 1.883),  # 1
        (32.72, 1.478, None),
        (35.423, 3.526, 1.84666),
        (161.893, d4, None),
        (17.416, 6.092, 1.51728),  # 5
        (-43.366, 0.8, 1.7552),
        (-103.785, 3.408, None),
        (0.0, 1.616, None),
        (29.419, 4.939, 1.48749),
        (-22.746, 0.1, None),  # 10
        (-23.002, 0.8, 1.883),
        (138.588, 5.545, None),
        (0.0, 14.545, None),
        (54.944, 2.549, 1.80518),
        (530.38, 7.382, None),  # 15
        (-12.995, 0.8, 1.497),
        (-82.993, d17, None),  # 17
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
