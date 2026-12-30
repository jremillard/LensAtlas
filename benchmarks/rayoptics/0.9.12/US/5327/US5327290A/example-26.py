"""Zoom lens, 5 elements, 39.3 to 86.6 mm, f/3.6 to 8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d11
    1: (9.408, 7.692822),
    2: (4.988, 22.38344),
    3: (2.04, 43.95741),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (1.5, -1.8344e-05, -2.1208e-08, 0.0, 0.0, 0.0),
    4: (0.0, 2.8614e-07, 5.2158e-08, 3.5127e-11, 0.0, 0.0),
    6: (-1.0, 3.2427e-05, 6.0231e-08, -5.6481e-10, -1.481e-11, 1.9944e-13),
    8: (0.0, 5.3837e-05, 3.2092e-07, -1.0082e-09, -3.5108e-11, 5.1709e-13),
    10: (0.0, 9.6372e-06, 1.3117e-07, -4.8279e-09, 7.7903e-11, 1.7155e-13),
}  # fmt: skip


def rows(d7, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (19.425, 1.8, 1.5168),  # 1
        (570.913, 0.95, None),
        (-19.271, 1.0, 1.77551),
        (-40.386, 4.675, None),
        (-515.44, 3.5, 1.5168),  # 5
        (-14.301, 2.0, None),
        (0.0, d7, None),
        (-28.404, 4.0, 1.75),
        (-31.797, 6.0, None),
        (-10.808, 1.044, 1.7545),  # 10
        (-31.774, d11, None),  # 11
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
