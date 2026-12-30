"""Zoom lens, 4 elements, 2.3 to 5.6 mm, f/2.95 to 4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.12  # no value depends on it

POSITIONS = {  # d2, d7, d9
    1: (10.247, 0.7, 1.493436),
    2: (3.184, 1.765, 1.508869),
    3: (1.0, 2.596, 1.471533),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.00097582, 0.00032128, -2.5843e-05, 5.9428e-07),
    2: (0.0, -0.0022569, 0.00054823, -7.9189e-05, 0.0),
    3: (0.0, -0.0019115, -0.00037996, 2.6434e-05, 0.0),
    5: (0.0, -0.038606, 0.059438, -0.058858, 0.0),
    6: (0.0, 0.0017925, -0.0096541, -0.0071627, 0.0),
}  # fmt: skip


def rows(d2, d7, d9):
    """Surfaces 1 to 9: radius (0 is flat), thickness, index."""
    return [
        (23.363, 1.2, 1.522),  # 1
        (3.48, d2, None),
        (3.586, 4.0, 1.5834),
        (2.8, 0.113, None),
        (3.426, 1.3, 1.522),  # 5
        (-2.9, 0.3, None),
        (0.0, d7, None),
        (0.0, 1.64, 1.5168),
        (0.0, d9, None),  # 9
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
