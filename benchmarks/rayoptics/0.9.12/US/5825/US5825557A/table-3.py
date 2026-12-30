"""Zoom lens, 7 elements, 39.5 to 130.03 mm, f/3.8 to 12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d14
    1: (16.0, 9.748308),
    2: (10.0, 30.577153),
    3: (5.0, 87.710055),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-22.86, -0.00011245, -2.6858e-06, 8.236e-08, -1.3162e-09),
    9: (2049.01, 8.3565e-05, -9.286e-07, 2.6989e-08, -2.1888e-10),
}  # fmt: skip


def rows(d8, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (-22.703, 2.09, 1.6516),  # 1
        (-97.255, 2.1, None),
        (87.26, 2.0, 1.49023),
        (-80.287, 0.55, None),
        (36.938, 2.28, 1.835),  # 5
        (14.139, 0.19, None),
        (13.541, 5.71, 1.48749),
        (-12.032, d8, None),
        (368.14, 1.3, 1.49023),
        (39.615, 0.7, None),  # 10
        (7735.94, 3.0, 1.68893),
        (-41.655, 4.18, None),
        (-10.678, 1.3, 1.713),
        (-42.258, d14, None),  # 14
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
