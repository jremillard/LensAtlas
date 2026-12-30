"""Eyepiece for an electronic viewfinder, 3 elements, 16.25 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.81  # no value depends on it

POSITIONS = {  # d3, d9
    1: (2.356, 1.296),
    2: (2.653, 1.0),
    3: (2.888, 0.765),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 0.000141723, 8.71566e-07, 0.0, 0.0),
    6: (-1.58996, -4.43891e-05, 0.0, 0.0, 0.0),
    8: (0.0, -0.00021638, 1.23073e-06, 0.0, 0.0),
    9: (-2.37653, 0.000280757, -6.01656e-06, 7.36244e-08, -3.23183e-10),
}  # fmt: skip


def rows(d3, d9):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (0.0, 1.2, 1.5168),  # 1
        (0.0, 4.0, None),
        (0.0, d3, None),
        (360.5328, 3.98, 1.85135),
        (-10.741, 3.4941, None),  # 5
        (-3.9583, 2.7, 1.6355),
        (-24.0245, 1.1973, None),
        (15.7773, 1.5013, 1.5348),
        (-8.5918, d9, None),
        (0.0, 0.8, 1.49171),  # 10
        (0.0, 19.0, None),
        (0.0, 0.0, None),  # 12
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
out["dioptre_1"] = None  # this program cannot calculate it
out["dioptre_2"] = None  # this program cannot calculate it
out["dioptre_3"] = None  # this program cannot calculate it
print(json.dumps(out))
