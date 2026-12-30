"""Zoom lens, 9 elements, 35.9 to 67.7 mm, f/2.9 to 3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d17
    1: (43.079, 43.618447),
    2: (17.213, 52.270657),
    3: (0.103, 63.039657),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, -5.8793e-06, -3.6783e-09, -3.2798e-12, -2.0737e-16),
}  # fmt: skip


def rows(d6, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (58.9267, 1.957, 1.72916),  # 1
        (27.2093, 9.691, None),
        (-195.5763, 1.595, 1.64),
        (59.6287, 3.827, None),
        (47.8307, 4.646, 1.834),  # 5
        (190.9372, d6, None),
        (54.411, 2.2, 1.49216),
        (267.1341, 0.1, None),
        (31.9972, 4.503, 1.617),
        (-192.6994, 3.763, None),  # 10
        (40.0207, 4.334, 1.7432),
        (-66.5344, 1.003, 1.7495),
        (54.6416, 1.442, None),
        (166.6187, 1.022, 1.7847),
        (20.7878, 5.174, None),  # 15
        (-158.8882, 4.851, 1.68893),
        (-35.7676, d17, None),  # 17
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
