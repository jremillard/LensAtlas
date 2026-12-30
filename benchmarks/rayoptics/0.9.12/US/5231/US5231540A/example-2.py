"""Zoom lens, 10 elements, 4.635 to 26.19 mm, f/1.21 to 1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.23  # no value depends on it

POSITIONS = {  # d3, d8, d13, d15, d19
    1: (0.7, 9.536, 2.6177, 1.8379, 1.005057),
    2: (5.4874, 4.7486, 1.33, 3.1256, 1.005049),
    3: (9.236, 1.0, 2.4191, 2.0365, 1.005061),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 6.6482e-05, 8.5614e-08, -1.1304e-08, 1.1999e-10),
    10: (0.0, -0.00053816, -2.6993e-05, 8.9122e-07, -2.7294e-08),
    14: (0.0, -0.0010114, -1.856e-05, 5.0994e-07, -7.9841e-09),
}  # fmt: skip


def rows(d3, d8, d13, d15, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (13.1382, 1.0, 1.84666),  # 1
        (9.4081, 6.395, 1.58913),
        (-45.198, d3, None),
        (125.1694, 0.8, 1.6968),
        (5.3509, 1.568, None),  # 5
        (-7.3911, 0.8, 1.618),
        (6.216, 1.669, 1.84666),
        (22.4163, d8, None),
        (0.0, 1.1, None),
        (6.0, 5.402, 1.58913),  # 10
        (-17.7551, 0.031, None),
        (57.453, 0.8, 1.84666),
        (7.2808, d13, None),
        (7.012, 3.89, 1.56384),
        (-9.7668, d15, None),  # 15
        (0.0, 4.0, 1.51633),
        (0.0, 1.0, None),
        (0.0, 0.79, 1.48749),
        (0.0, d19, None),  # 19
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
