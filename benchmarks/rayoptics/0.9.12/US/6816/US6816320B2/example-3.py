"""Zoom projection lens, 17.2 to 20.4 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.86  # no value depends on it

POSITIONS = {  # d7, d9, d11, d17
    1: (2.37, 9.92, 21.78, 0.55),
    2: (1.96, 0.55, 24.68, 7.43),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-0.6497, 6.834e-07, -4.593e-08, 2.774e-10, -9.143e-13, 1.046e-15),
    17: (-0.4413, 1.169e-06, 2.261e-09, -1.199e-11, -6.98e-14, 3.333e-16),
}  # fmt: skip


def rows(d7, d9, d11, d17):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (41.822, 1.65, 1.705),  # 1
        (20.338, 0.05, 1.526),
        (17.00102, 13.9, None),
        (-47.727, 1.5, 1.605),
        (42.13, 4.22, None),  # 5
        (-24464.713, 2.45, 1.839),
        (-144.72, d7, None),
        (75.215, 3.72, 1.839),
        (-145.29, d9, None),
        (33.852, 3.77, 1.735),  # 10
        (431.918, d11, None),
        (-22.539, 1.25, 1.854),
        (32.138, 7.93, 1.489),
        (-31.47, 0.2, None),
        (170.672, 6.68, 1.591),  # 15
        (-26.482, 0.05, 1.526),
        (-27.63194, d17, None),
        (43.286, 5.01, 1.727),
        (-230.165, 5.0, None),
        (0.0, 29.2, 1.518),  # 20
        (0.0, 4.517786, None),  # 21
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
