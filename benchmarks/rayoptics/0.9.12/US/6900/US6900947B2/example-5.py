"""Zoom lens, 12 elements, 4.8 to 14.4 mm, f/2.4 to 4.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.24  # no value depends on it

POSITIONS = {  # d7, d14, d18, d22
    1: (14.836, 0.726, 6.703, 1.00618),
    2: (7.674, 11.724, 2.867, 0.9941175),
    3: (0.6, 21.069, 0.595, 1.030663),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 2.7232e-05, 3.9408e-06, -1.4135e-07, 2.1831e-09),
    2: (0.0, -0.00034005, -5.4077e-06, 1.1468e-07, -2.6766e-08),
    9: (0.0, -0.00018052, -1.3514e-06, -1.5509e-07, 3.5394e-09),
    17: (0.0, 0.00035361, 1.8176e-05, 1.3001e-06, 9.9636e-08),
    18: (0.0, 0.00070533, 3.9821e-05, -1.9361e-06, 3.3293e-07),
}  # fmt: skip


def rows(d7, d14, d18, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (18.302, 0.7, 1.77377),  # 1
        (5.33, 2.312, None),
        (0.0, 7.3, 1.84666),
        (0.0, 1.058, None),
        (-10.423, 0.7, 1.67003),  # 5
        (12.817, 2.059, 1.834),
        (-14.332, d7, None),
        (0.0, 0.1, None),
        (6.792, 1.764, 1.7433),
        (-63.33, 2.457, 1.56883),  # 10
        (-138.507, 0.7, 1.7552),
        (5.578, 0.831, None),
        (17.227, 1.267, 1.713),
        (-23.244, d14, None),
        (-11.747, 0.7, 1.6727),  # 15
        (-169.983, 0.2, None),
        (9.384, 2.179, 1.522),
        (-13.516, d18, None),
        (0.0, 1.4, 1.54426),
        (0.0, 0.5, None),  # 20
        (0.0, 0.5, 1.5168),
        (0.0, d22, None),  # 22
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
