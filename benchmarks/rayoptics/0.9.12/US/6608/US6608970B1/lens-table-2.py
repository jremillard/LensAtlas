"""Zoom lens, 8 elements, 39.3 to 122.25 mm, f/5.6 to 12.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d15
    1: (11.7, 8.670493),
    2: (5.37, 32.1032),
    3: (1.78, 73.42458),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    10: (0.0, 7.101e-05, -1.6049e-07, 2.6141e-08, -6.7347e-10, 4.2686e-12),
    11: (0.0, 1.6346e-05, -7.1488e-07, 1.4268e-08, -1.9005e-10, 0.0),
}  # fmt: skip


def rows(d9, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (18.4636, 2.0867, 1.651),  # 1
        (67.6527, 1.4926, None),
        (-17.5956, 2.1224, 1.83481),
        (15.0282, 3.5931, 1.48749),
        (-17.2065, 1.1723, None),  # 5
        (30.3666, 1.2995, 1.804),
        (16.8734, 3.5915, 1.54814),
        (-16.1815, 1.0, None),
        (0.0, d9, None),
        (-177.7449, 2.5999, 1.52542),  # 10
        (203.1547, 0.3492, None),
        (48.5, 1.9752, 1.5927),
        (284.6343, 4.9357, None),
        (-10.6981, 1.7867, 1.734),
        (-50.6583, d15, None),  # 15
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
