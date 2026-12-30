"""Zoom lens, 10 elements, 4.63 to 44.11 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12  # not given in the patent
EPD = 0.23  # no value depends on it

POSITIONS = {  # d6, d11, d13, d17, d19
    1: (1.0, 19.2, 5.97, 7.08, 1.00801),
    2: (11.06, 9.14, 2.88, 10.17, 1.019239),
    3: (16.9, 3.3, 4.92, 8.13, 1.016745),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (-1.0389, 5.6732e-05, 5.6748e-06, -7.2019e-07, 0.0),
    11: (0.0044193, -9.4066e-05, -9.8544e-06, 1.2782e-08, 6.6205e-09),
    12: (-2.6747, 5.0118e-05, 1.5318e-06, -1.0196e-07, 1.3842e-09),
    14: (-0.090173, -8.3787e-05, -2.1086e-06, 1.2849e-07, -1.7031e-09),
    17: (-0.19878, 0.00015208, 1.3108e-07, 2.7325e-08, -5.653e-10),
}  # fmt: skip


def rows(d6, d11, d13, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (43.975, 1.2, 1.583),  # 1
        (16.758, 0.2, None),
        (16.927, 6.8, 1.48749),
        (-62.088, 0.2, None),
        (17.233, 3.1, 1.5254),  # 5
        (48.592, d6, None),
        (-62.078, 0.55, 1.72916),
        (5.1, 2.35, None),
        (-10.304, 1.2, 1.5254),
        (7.348, 2.4, 1.583),  # 10
        (-33.796, d11, None),
        (14.856, 2.9, 1.492),
        (-50.0, d13, None),
        (16.187, 4.5, 1.5254),
        (-10.192, 1.3, 1.5834),  # 15
        (11.14, 4.3, 1.5254),
        (-12.758, d17, None),
        (0.0, 4.9, 1.51633),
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
