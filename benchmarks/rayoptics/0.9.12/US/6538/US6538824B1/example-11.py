"""Zoom lens, 8 elements, 5.0999 to 14.70617 mm, f/2.5214 to 4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.25  # no value depends on it

POSITIONS = {  # d8, d14, d16, d21
    1: (13.84782, 1.91123, 1.8912, 0.372076),
    2: (5.58395, 8.49778, 1.0, 0.341359),
    3: (1.9, 13.77965, 1.0, 0.338607),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, -0.00040241, -2.3596e-05, -1.8718e-06),
    13: (0.0, -0.00064358, 5.1034e-06, 5.9906e-06),
}  # fmt: skip


def rows(d8, d14, d16, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (55.0608, 1.48, 1.84666),  # 1
        (-210.3988, 0.15, None),
        (58.5014, 0.7, 1.8061),
        (6.9103, 2.1504, None),
        (-3974000.0, 0.7, 1.7725),  # 5
        (22.4439, 0.15, None),
        (9.2836, 1.68, 1.84666),
        (17.7842, d8, None),
        (0.0, 0.8, None),
        (4.2409, 2.9, 1.8061),  # 10
        (-15240000.0, 0.7, 1.84666),
        (3.1782, 0.8605, None),
        (6.0183, 1.66, 1.8061),
        (34.6909, d14, None),
        (34.2725, 1.93, 1.72916),  # 15
        (-15.9762, d16, None),
        (0.0, 1.01, 1.51633),
        (0.0, 1.44, 1.54771),
        (0.0, 0.8, None),
        (0.0, 0.8, 1.51633),  # 20
        (0.0, d21, None),  # 21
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
