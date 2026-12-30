"""Zoom lens, 8 elements, 9 to 54 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.45  # no value depends on it

POSITIONS = {  # d5, d9, d12, d16
    1: (3.0, 31.742, 11.535, 24.411912),
    2: (21.459, 13.283, 9.814, 26.133508),
    3: (33.97, 0.772, 13.114, 22.833515),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0, 0.00019285, -3.5748e-07, -5.1052e-10),
    16: (0.0, 0.00017821, 5.3164e-07, 4.1018e-09),
}  # fmt: skip


def rows(d5, d9, d12, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (122.4981, 2.0, 1.80518),  # 1
        (37.8965, 8.4999, 1.60311),
        (-432.5984, 0.1348, None),
        (39.5629, 4.5, 1.70154),
        (302.2655, d5, None),  # 5
        (-13.7728, 0.8, 1.883),
        (17.8044, 5.7323, None),
        (-36.1496, 1.5, 1.84666),
        (-16.5595, d9, None),
        (0.0, 3.4966, None),  # 10
        (23.0039, 3.481, 1.7495),
        (66.9264, d12, None),
        (-11.7574, 0.7, 1.84666),
        (-41.4349, 0.5702, None),
        (25.0665, 3.3, 1.60311),  # 15
        (-10.6673, d16, None),  # 16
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
