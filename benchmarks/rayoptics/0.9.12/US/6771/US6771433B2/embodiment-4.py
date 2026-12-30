"""Zoom lens, 9 elements, 5.97 to 16.88 mm, f/2.62 to 4.36. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.3  # no value depends on it

POSITIONS = {  # d6, d15, d17, d19
    1: (20.636, 2.137, 5.24, 1.001531),
    2: (8.566, 8.266, 4.611, 1.001589),
    3: (1.584, 18.481, 3.042, 1.001361),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    4: (0.0, -0.000390444, -8.14745e-06, 4.05425e-07, -2.37422e-08, 4.83887e-10, -3.00058e-13, -1.47703e-13, 1.35176e-15),
    8: (0.0, -0.000119781, -9.5708e-07, -1.21055e-08, -4.7452e-10, 0.0, 0.0, 0.0, 0.0),
    15: (0.0, 6.26695e-05, -1.56604e-06, 2.74416e-07, -2.31852e-08, 0.0, 0.0, 0.0, 0.0),
    16: (0.0, -4.48058e-05, 4.63819e-06, -2.28407e-07, 4.3743e-09, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d15, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (70.388, 1.2, 1.7725),  # 1
        (10.023, 1.26, None),
        (17.18, 1.2, 1.7433),
        (7.054, 2.98, None),
        (15.475, 2.49, 1.71736),  # 5
        (-592.689, d6, None),
        (0.0, 1.0, None),
        (8.278, 1.84, 1.6935),
        (48.706, 2.86, None),
        (12.452, 1.0, 1.84666),  # 10
        (5.338, 0.16, None),
        (5.761, 1.67, 1.48749),
        (10.083, 0.62, None),
        (25.534, 1.64, 1.58913),
        (-33.377, d15, None),  # 15
        (15.427, 1.76, 1.58913),
        (42.788, d17, None),
        (0.0, 3.33, 1.5168),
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
