"""Zoom lens, 9 elements, 28.84 to 101.42 mm, f/3.4 to 9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d11, d13, d17
    1: (9.0, 1.0, 2.78, 14.06, 7.471585),
    2: (12.58, 4.96, 5.15, 4.07, 34.94536),
    3: (0.8, 6.42, 5.81, 0.75, 70.29078),
}

ASPHERES = {  # surface: K, A4, A6
    9: (4.986, -3.292e-06, 5.482e-07),
    13: (-3.21, -7.421e-05, 2.271e-07),
    14: (-0.7195, -1.991e-06, -5.659e-08),
}  # fmt: skip


def rows(d4, d7, d11, d13, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (-65.07, 1.3, 1.48749),  # 1
        (23.64, 2.72, None),
        (26.42, 2.2, 1.69895),
        (58.53, d4, None),
        (14.74, 1.0, 1.84666),  # 5
        (12.31, 3.2, 1.48749),
        (-51.23, d7, None),
        (0.0, 1.5, None),
        (-21.12, 1.5, 1.6932),
        (-29.42, 2.0, 1.84666),  # 10
        (-107.14, d11, None),
        (-262.99, 3.6, 1.7725),
        (-16.08, d13, None),
        (-20.02, 2.5, 1.84666),
        (-15.59, 0.27, None),  # 15
        (-15.13, 2.0, 1.7725),
        (375.01, d17, None),  # 17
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
