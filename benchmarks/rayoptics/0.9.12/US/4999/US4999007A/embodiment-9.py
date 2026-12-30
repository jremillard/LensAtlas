"""Zoom lens, 4 elements, 7 to 14 mm, f/2.8 to 3.09. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.35  # no value depends on it

POSITIONS = {  # d2, d4, d5, d9
    1: (47.256, 1.0, 4.329, 14.511845),
    2: (23.136, 1.866, 3.082, 15.759111),
    3: (5.647, 0.775, 1.0, 17.840795),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 2.5175e-06, 9.2098e-09, -2.0519e-11),
    9: (0.0, 0.00050419, -2.4167e-06, 6.1558e-07),
}  # fmt: skip


def rows(d2, d4, d5, d9):
    """Surfaces 1 to 9: radius (0 is flat), thickness, index."""
    return [
        (103.7703, 1.0, 1.6968),  # 1
        (20.9675, d2, None),
        (14.685, 1.6489, 1.71736),
        (94.4622, d4, None),
        (0.0, d5, None),  # 5
        (-5.8073, 1.1163, 1.78472),
        (-92.4892, 0.2236, None),
        (27.8641, 2.0, 1.7865),
        (-6.5513, d9, None),  # 9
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
