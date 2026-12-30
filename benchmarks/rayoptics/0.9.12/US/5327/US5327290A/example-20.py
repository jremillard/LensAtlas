"""Zoom lens, 4 elements, 39.3 to 86.6 mm, f/3.6 to 8.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d9
    1: (6.125, 23.064, 9.828088),
    2: (6.475, 18.085, 25.91295),
    3: (7.125, 14.5, 50.76273),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-0.02777, -8.3452e-05, -4.7778e-07, 0.0, 0.0, 0.0),
    4: (-0.03137, 3.1118e-05, 2.5972e-08, 0.0, 0.0, 0.0),
    6: (-0.35026, 2.3514e-05, 1.7102e-07, 0.0, 0.0, 0.0),
    8: (0.1397, 2.4642e-05, -6.95e-08, -2.4988e-10, -2.293e-12, -3.6189e-14),
    9: (-0.00915, 1.9054e-06, 2.1879e-08, -7.0301e-10, 1.4671e-12, 1.9487e-15),
}  # fmt: skip


def rows(d4, d7, d9):
    """Surfaces 1 to 9: radius (0 is flat), thickness, index."""
    return [
        (-37.74, 1.8, 1.5168),  # 1
        (-15.22, 1.0, None),
        (-17.076, 1.0, 1.77551),
        (148.974, d4, None),
        (29.51, 4.5, 1.5168),  # 5
        (-13.439, 2.0, None),
        (0.0, d7, None),
        (-14.708, 1.044, 1.7495),
        (-210.408, d9, None),  # 9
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
