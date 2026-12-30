"""Zoom lens, 4 elements, 39 to 112.42 mm, f/3.57 to 10.29. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d9
    1: (16.846, 7.194736),
    2: (7.997, 31.38831),
    3: (2.804, 72.31933),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (0.0, 0.0, -0.00013881818, 0.0, -6.6851676e-07, 0.0, 3.9837139e-10, 0.0, 3.790926e-11, 0.0, -7.1984486e-13, 0.0, 0.0, 0.0, 0.0),
    2: (0.0, 0.0, -9.4535488e-05, 0.0, -7.7143702e-07, 0.0, 1.8131231e-08, 0.0, -1.1276815e-10, 0.0, -6.7650271e-13, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, -0.00013778319, 0.0001452362, -3.1110873e-05, 3.6083467e-06, 8.3483415e-08, -2.2804377e-08, -1.7808179e-09, 1.8075323e-10, 1.0012814e-11, -9.2094139e-13, 1.5342468e-16, 2.5197592e-16, 3.8656385e-17, 4.338438e-18),
    7: (0.0, -0.00013968546, 5.9071111e-05, -8.394953e-06, -1.434269e-07, 6.2816253e-08, 2.6098631e-08, -4.168004e-09, 8.266612e-11, 9.8006969e-12, -8.6700682e-13, 4.2720625e-14, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d9):
    """Surfaces 1 to 9: radius (0 is flat), thickness, index."""
    return [
        (30.693, 2.549, 1.84506),  # 1
        (19.745, 4.716, None),
        (86.109, 4.971, 1.51823),
        (-13.62, 1.784, None),
        (0.0, d5, None),  # 5
        (-58.665, 3.441, 1.5251),
        (-29.248, 5.098, None),
        (-12.108, 1.147, 1.713),
        (-63.788, d9, None),  # 9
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
