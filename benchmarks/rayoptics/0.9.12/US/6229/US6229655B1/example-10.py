"""Zoom lens, 7 elements, 5.4 to 10.5 mm, f/2.75 to 3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.27  # no value depends on it

POSITIONS = {  # d6, d13, d15, d17
    1: (10.102, 1.0, 1.055, 2.020318),
    2: (5.348, 3.88, 0.8, 2.034501),
    3: (1.5, 6.996, 1.067, 1.983722),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.00019398, 4.7895e-07, 4.6069e-08),
    14: (0.0, -0.00037579, -1.1089e-06, 8.7379e-08),
}  # fmt: skip


def rows(d6, d13, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (17.928, 1.2, 1.5834),  # 1
        (9.608, 1.325, None),
        (19.41, 0.9, 1.8028),
        (5.204, 1.288, None),
        (7.294, 1.94, 1.84666),  # 5
        (14.586, d6, None),
        (0.0, 1.5, None),
        (6.594, 4.206, 1.81063),
        (-10.411, 0.208, None),
        (-7.27, 0.6, 1.70098),  # 10
        (5.447, 0.504, None),
        (10.684, 2.062, 1.7545),
        (-20.769, d13, None),
        (6.351, 2.209, 1.5251),
        (12.184, d15, None),  # 15
        (0.0, 3.4, 1.54426),
        (0.0, d17, None),  # 17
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
