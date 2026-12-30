"""Zoom lens, 7 elements, 5.02 to 12.01 mm, f/2.88 to 4.67. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.25  # no value depends on it

POSITIONS = {  # d4, d9, d11, d15
    1: (10.76, 2.43, 2.7, 1.557328),
    2: (4.41, 2.34, 7.07, 1.563862),
    3: (1.91, 2.55, 11.13, 1.569305),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.00189, 0.000623845, 3.20633e-06, 1.92007e-08, -4.78566e-09),
    6: (0.165207, -0.000664943, 1.05354e-05, -1.76516e-05, 7.92638e-07),
    9: (0.0, 0.00357839, 0.000652624, -0.000137864, 2.444e-05),
}  # fmt: skip


def rows(d4, d9, d11, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (74.098, 1.3, 1.80238),  # 1
        (3.845, 1.49, None),
        (7.209, 1.9, 1.84666),
        (23.714, d4, None),
        (0.0, 0.7, None),  # 5
        (4.095, 2.2, 1.7433),
        (-18.137, 0.2, None),
        (-75.585, 0.7, 1.83243),
        (4.673, d9, None),
        (34.98, 1.2, 1.772499),  # 10
        (-55.825, d11, None),
        (11.631, 1.9, 1.48749),
        (-38.409, 0.6, None),
        (0.0, 2.61, 1.51633),
        (0.0, d15, None),  # 15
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
