"""Zoom lens, 11 elements, 4.7 to 13.63 mm, f/2.8 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.23  # no value depends on it

POSITIONS = {  # d4, d8, d12, d19, d25
    1: (1.0, 13.974, 0.5, 1.143, 1.187519),
    2: (1.55, 4.376, 5.073, 5.618, 1.185227),
    3: (1.0, 0.945, 2.603, 12.069, 1.180591),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 0.00087396872, -3.0397334e-05, 7.4909239e-07, -7.1781784e-09),
    6: (0.0, 0.00082198127, -3.3486093e-05, 7.466179e-07, -7.7317664e-09),
    18: (0.0, -5.7027267e-05, -0.00015173011, -8.5190287e-06, 0.0),
    19: (0.0, 0.00080317196, -0.00011792837, -1.2597351e-05, 0.0),
    20: (0.0, -0.002204367, 0.00023264595, -1.2158021e-05, 1.20294e-07),
    21: (0.0, -0.00044995495, 0.00016400088, -5.8139874e-06, 0.0),
}  # fmt: skip


def rows(d4, d8, d12, d19, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (30.317, 0.9, 1.85),  # 1
        (9.248, 2.5, None),
        (0.0, 9.5, None),
        (0.0, d4, None),
        (89.104, 1.1, 1.522),  # 5
        (7.292, 1.09, None),
        (8.688, 1.5, 1.80518),
        (17.828, d8, None),
        (57.157, 2.152, 1.6935),
        (-8.089, 0.01, 1.514),  # 10
        (-8.089, 0.8, 1.84666),
        (-15.704, d12, None),
        (0.0, 1.007, None),
        (6.736, 6.2, 1.7545),
        (-5.747, 0.01, 1.514),  # 15
        (-5.747, 1.058, 1.84666),
        (3.969, 1.0, None),
        (5.495, 1.3, 1.522),
        (9.536, d19, None),
        (-20.361, 2.0, 1.522),  # 20
        (-5.452, 0.6, None),
        (0.0, 1.667, 1.5168),
        (0.0, 0.5, None),
        (0.0, 0.8, 1.5168),
        (0.0, d25, None),  # 25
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
