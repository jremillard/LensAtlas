"""Zoom lens, 6 elements, 23.3 to 97 mm, f/4.6 to 11.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d11, d13
    1: (0.54306, 2.14139, 9.12343, 4.50047),
    2: (7.07095, 6.1396, 4.10938, 20.40028),
    3: (12.94157, 9.46476, 1.09997, 50.07177),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 5.4751e-06, 3.0824e-07, -4.825e-09, -1.8072e-13),
    11: (-0.0649, 0.00019397, 1.0963e-06, -5.2102e-08, 7.7101e-10),
    12: (-1.1814, 5.8573e-05, 2.7718e-07, -1.7293e-08, 3.3709e-11),
}  # fmt: skip


def rows(d4, d7, d11, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (-26.8442, 1.5, 1.84666),  # 1
        (-70.5797, 0.1449, None),
        (37.4414, 3.1808, 1.48749),
        (-64.0264, d4, None),
        (12.7493, 2.0195, 1.72825),  # 5
        (18.8406, 3.0428, None),
        (0.0, d7, None),
        (-9.1301, 1.5428, 1.80518),
        (-12.3479, 0.2, None),
        (19.8198, 5.2664, 1.48749),  # 10
        (-12.2303, d11, None),
        (-9.6622, 1.5, 1.72916),
        (1270.6906, d13, None),  # 13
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
