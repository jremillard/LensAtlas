"""Zoom lens, 7 elements, 39 to 101.7 mm, f/4.6 to 9.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d14
    1: (12.52, 9.039733),
    2: (7.13, 29.09309),
    3: (3.8, 61.41963),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-1.822497, 1.02437e-05, -4.52117e-09, 7.21944e-10, 1.28617e-11),
    9: (-328.19672, 5.22697e-05, 5.86355e-07, 3.3818e-09, 4.38237e-11),
    10: (0.002008, -1.06276e-06, 1.07564e-07, -1.07332e-08, 1.33536e-10),
}  # fmt: skip


def rows(d8, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (20.188, 2.24, 1.5231),  # 1
        (97.366, 1.2, None),
        (-17.041, 2.17, 1.883),
        (44.952, 0.1, None),
        (30.832, 3.75, 1.5263),  # 5
        (-23.87, 1.25, None),
        (35.188, 3.3, 1.497),
        (-16.612, d8, None),
        (-95.812, 5.04, 1.53172),
        (-15.856, 1.31, None),  # 10
        (-10.791, 1.5, 1.6968),
        (-30.956, 2.58, None),
        (-12.502, 1.5, 1.497),
        (-80.21, d14, None),  # 14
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
