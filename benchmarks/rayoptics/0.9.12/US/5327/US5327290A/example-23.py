"""Zoom lens, 5 elements, 39.3 to 86.6 mm, f/3.6 to 8.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d11
    1: (4.675, 10.951, 10.260422),
    2: (5.175, 5.601, 27.872337),
    3: (5.675, 2.04, 54.063316),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (1.5, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-1.0, 4.3878e-05, 6.3853e-08, -9.1277e-10, -1.2947e-11, 2.2813e-13),
    8: (0.0, 4.3511e-05, 9.2644e-08, -1.6787e-10, -3.8739e-11, 4.1589e-13),
    10: (0.0, 5.8142e-06, 9.3781e-08, -4.6268e-09, 7.8204e-11, 1.3156e-13),
}  # fmt: skip


def rows(d4, d7, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (30.256, 1.8, 1.5168),  # 1
        (365.873, 0.92, None),
        (-17.429, 1.0, 1.77551),
        (-88.659, d4, None),
        (24.217, 3.5, 1.5168),  # 5
        (-16.143, 2.0, None),
        (0.0, d7, None),
        (-38.699, 4.0, 1.7552),
        (-32.368, 6.0, None),
        (-10.771, 1.044, 1.7495),  # 10
        (-34.595, d11, None),  # 11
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
