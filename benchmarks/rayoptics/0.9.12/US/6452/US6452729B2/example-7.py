"""Zoom lens, 10 elements, 5 to 15 mm, f/2.76 to 2.94. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.25  # no value depends on it

POSITIONS = {  # d6, d15, d17, d21
    1: (11.986, 1.045, 0.8, 1.198269),
    2: (3.972, 1.15, 5.637, 1.195756),
    3: (0.8, 1.072, 11.921, 1.192897),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 0.0013649, -7.8501e-05, 2.1685e-06),
    4: (0.0, 0.00084258, -7.6339e-05, 1.6125e-06),
    14: (0.0, 0.00082563, 0.00025862, -1.1693e-05),
    15: (0.0, 0.0034902, 0.00032802, 1.1504e-05),
    17: (0.0, -0.00061849, -2.3169e-05, 5.2843e-07),
}  # fmt: skip


def rows(d6, d15, d17, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (10.526, 1.2, 1.85),  # 1
        (4.966, 3.289, None),
        (-15.064, 0.8, 1.522),
        (20.985, 0.8, None),
        (16.377, 1.5, 1.84666),  # 5
        (1576.442, d6, None),
        (0.0, 0.6, None),
        (11.299, 2.254, 1.7545),
        (-51.353, 0.1, None),
        (5.715, 3.0, 1.651),  # 10
        (-57.046, 0.01, 1.514),
        (-57.048, 0.7, 1.84666),
        (5.798, 1.217, None),
        (-37.341, 1.5, 1.5834),
        (-11.592, d15, None),  # 15
        (-6.249, 1.0, 1.84666),
        (-10.713, d17, None),
        (15.021, 1.8, 1.7433),
        (-34.378, 0.7, None),
        (0.0, 2.0, 1.5168),  # 20
        (0.0, d21, None),  # 21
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
