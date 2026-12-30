"""Zoom projection lens, 9 elements, 9.8 to 14.7 mm, f/1.9 to 2.21. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.49  # no value depends on it

POSITIONS = {  # d8, d10, d16
    1: (40.64, 2.36, 2.0),
    2: (26.26, 3.07, 10.65),
    3: (18.39, 3.44, 18.04),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 2.49242e-05, -7.37664e-08, 1.29614e-10, -7.16408e-16, 0.0),
    4: (-0.25, 1.55907e-05, -9.02703e-08, -4.24926e-10, 2.60431e-12, -4.55866e-15),
    14: (0.0, 2.00087e-05, 7.51651e-09, 1.15198e-10, -5.53157e-13, 0.0),
}  # fmt: skip


def rows(d8, d10, d16):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (37.656, 2.5, 1.7725),  # 1
        (22.28, 5.48, None),
        (31.994, 3.5, 1.525),
        (17.774, 11.91, None),
        (-108.077, 1.4, 1.7725),  # 5
        (26.062, 5.92, None),
        (37.205, 5.5, 1.68893),
        (-174.613, d8, None),
        (28.861, 3.38, 1.69895),
        (-293.967, d10, None),  # 10
        (0.0, 7.91, None),
        (-28.809, 3.5, 1.84666),
        (34.439, 7.71, 1.58913),
        (-53.219, 3.12, None),
        (-196.938, 6.5, 1.497),  # 15
        (-22.34, d16, None),
        (36.014, 6.2, 1.48749),
        (-112.32, 5.0, None),
        (0.0, 27.6, 1.5168),
        (0.0, 3.0, None),  # 20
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
