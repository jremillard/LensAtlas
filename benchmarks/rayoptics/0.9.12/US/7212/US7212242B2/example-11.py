"""Zoom lens, 4 elements, 4.38 to 16.9 mm, f/2.84 to 5.07. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.22  # no value depends on it

POSITIONS = {  # d4, d9
    1: (25.2, 7.72),
    2: (9.37, 11.24),
    3: (1.0, 18.43),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.00093341, -1.30751e-05, 6.70483e-08),
    2: (0.0, -0.000618417, 4.1018e-05, -7.84432e-07),
    3: (0.0, -0.00101784, 4.66075e-06, 1.15224e-07),
    4: (0.0, -0.000378733, -7.08997e-06, 1.63277e-07),
    6: (0.0, -0.00080453, -3.34025e-05, -6.46621e-06),
    7: (0.0, 0.00252254, -0.000458004, 3.15723e-05),
    8: (0.0, 0.00740135, -0.000303505, 1.41481e-05),
    9: (0.0, 0.00867706, 0.000194947, 2.90374e-05),
}  # fmt: skip


def rows(d4, d9):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (-21.847, 1.2, 1.883),  # 1
        (6.937, 2.47, None),
        (9.213, 2.21, 1.84666),
        (32.046, d4, None),
        (0.0, 0.8, None),  # 5
        (3.998, 3.54, 1.497),
        (-21.908, 0.0, None),
        (-33.149, 0.8, 1.84666),
        (17.323, d9, None),
        (0.0, 1.44, 1.54771),  # 10
        (0.0, 0.8, None),
        (0.0, 0.8, 1.51633),
        (0.0, 1.0, None),  # 13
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
