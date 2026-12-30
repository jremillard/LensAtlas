"""Zoom lens, 7 elements, 52.5 to 9.25 mm, f/2.25 to 1.63. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d8, d9, d15, d17
    1: (27.94, 2.9, 6.1, 5.0, 7.791978),
    2: (13.286, 17.554, 2.456, 8.644, 7.791249),
    3: (2.0, 28.84, 5.108, 5.992, 7.790453),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 2.5437e-07, -2.4898e-10, 2.8161e-11),
    6: (0.0, -0.0001988, 3.5981e-07, -4.3102e-08),
    10: (0.0, -1.4843e-05, -1.7778e-07, 4.4457e-10),
    14: (0.0, -0.00012716, 3.1969e-07, 5.0205e-10),
}  # fmt: skip


def rows(d4, d8, d9, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (30.622, 1.5, 1.84666),  # 1
        (19.779, 1.4, None),
        (21.854, 5.3, 1.713),
        (-326.475, d4, None),
        (-35.938, 1.1, 1.7725),  # 5
        (8.681, 2.1, None),
        (14.632, 3.0, 1.84666),
        (30.822, d8, None),
        (0.0, d9, None),
        (15.467, 4.5, 1.7725),  # 10
        (-73.721, 5.3, None),
        (-19.802, 2.5, 1.84666),
        (22.058, 1.8, None),
        (23.352, 4.3, 1.713),
        (-15.097, d15, None),  # 15
        (0.0, 5.0, 1.5168),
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
