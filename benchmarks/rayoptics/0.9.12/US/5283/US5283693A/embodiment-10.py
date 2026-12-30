"""Zoom lens, 5 elements, 28.8 to 68 mm, f/4.6 to 5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10
    1: (39.55, 53.067943),
    2: (17.688, 67.30851),
    3: (3.5, 89.129257),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 5.8892e-06, 4.8505e-08, -3.8701e-10, 6.5002e-13, -2.2233e-16),
    2: (0.0, -9.4516e-06, 3.9665e-08, -2.151e-11, -1.2936e-12, -1.3875e-14),
    4: (0.0, -7.8692e-06, -2.2629e-09, -7.7105e-10, 4.1977e-12, -8.4804e-15),
    5: (0.0, -2.1705e-07, -8.3224e-09, -1.1419e-10, -5.6839e-13, 6.6732e-15),
    7: (0.0, -9.7076e-06, -4.616e-08, 2.6689e-10, -1.5883e-12, 3.5263e-15),
    8: (0.0, 1.9211e-05, -3.5547e-08, -7.5079e-10, -2.3221e-12, 6.0653e-14),
    9: (0.0, -8.1788e-06, -6.7632e-08, -1.0159e-09, 4.2857e-13, 2.3794e-15),
}  # fmt: skip


def rows(d4, d10):
    """Surfaces 1 to 10: radius (0 is flat), thickness, index."""
    return [
        (158.476, 1.459, 1.7885),  # 1
        (15.259, 6.074, None),
        (34.345, 4.906, 1.70055),
        (428.888, d4, None),
        (20.364, 5.353, 1.58913),  # 5
        (-4030.47, 5.668, None),
        (-65.568, 3.056, 1.84666),
        (113.811, 3.017, None),
        (-37.508, 2.812, 1.5168),
        (-17.384, d10, None),  # 10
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
