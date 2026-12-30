"""Zoom lens, 8 elements, 29 to 77.8 mm, f/2.9 to 5.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.1  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d14
    1: (9.48, 4.4),
    2: (4.48, 21.21),
    3: (2.0, 43.81),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    4: (0.0, 0.00010386, 1.4209e-07, -8.8495e-09, 1.2477e-10, -1.0367e-12, 3.6556e-15),
    7: (0.0, 4.2721e-05, 1.2484e-07, 9.7079e-09, -1.8444e-10, 1.8644e-12, -7.7975e-15),
    8: (0.0, 0.00011339, 4.8165e-07, 1.8776e-08, -5.7571e-10, 8.9994e-12, -4.6768e-14),
}  # fmt: skip


def rows(d7, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (-16.202, 5.18, 1.7762),  # 1
        (-48.885, 0.1, None),
        (15.667, 4.4, 1.5343),
        (-42.958, 0.16, None),
        (108.68, 1.0, 1.8127),  # 5
        (23.623, 4.96, 1.4891),
        (-16.06, d7, None),
        (-425.2, 4.04, 1.4891),
        (-35.43, 1.35, None),
        (-14.147, 1.0, 1.7162),  # 10
        (-251.46, 2.8, 1.7617),
        (-22.503, 3.0, None),
        (-10.583, 1.22, 1.7762),
        (-44.445, d14, None),  # 14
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
