"""Zoom lens, 5 elements, 6.1 to 17.5 mm, f/4.1 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.31  # no value depends on it

POSITIONS = {  # d4, d9, d13
    1: (16.006, 3.0, 1.255497),
    2: (7.538, 5.747, 1.255917),
    3: (1.0, 11.784, 1.254969),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, -9.523e-05, 4.5464e-06, 1.6971e-07, 1.3904e-09, 1.0324e-11),
    4: (0.0, -0.00056546, -6.9129e-06, -2.5933e-09, -5.4702e-09, -1.9302e-11),
    8: (0.0, 0.004297, 0.00029909, 8.568e-06, 7.6361e-09, 9.0722e-11),
    9: (0.0, 0.0047258, 0.00034027, 1.5656e-05, 1.2088e-08, 9.2646e-11),
}  # fmt: skip


def rows(d4, d9, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (33.297, 0.6, 1.61293),  # 1
        (4.725, 1.9, None),
        (15.092, 1.9, 1.84666),
        (39.019, d4, None),
        (0.0, 0.8, None),  # 5
        (4.532, 2.6, 1.618),
        (182.262, 1.5, None),
        (-4.478, 1.0, 1.84666),
        (-6.737, d9, None),
        (0.0, 4.3, 1.5168),  # 10
        (0.0, 2.8, None),
        (0.0, 1.2, 1.58913),
        (-14.546, d13, None),  # 13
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
