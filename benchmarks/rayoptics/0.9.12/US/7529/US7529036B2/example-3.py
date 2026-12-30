"""Zoom projection lens, 11 elements, 16.74 to 26.7 mm, f/2.25 to 2.96. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12  # not given in the patent
EPD = 0.84  # no value depends on it

POSITIONS = {  # d9, d13, d21, d23
    1: (22.7, 1.03, 33.5, -0.4664772),
    2: (12.37, 2.22, 38.51, -0.5628549),
    3: (4.2, 3.95, 44.48, -0.7046033),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11
    14: (0.2026293, 0.0021622432, -0.0013714589, 0.00043902157, -6.5281237e-05, 2.0206089e-06, 4.8411472e-07, -3.2480334e-08, -2.1514392e-09, 1.8075914e-10),
    15: (-114.9230008, 0.0022533338, -0.0019898425, 0.00055498001, -7.1599954e-05, 2.6290302e-06, 1.2997889e-07, 3.344287e-08, -7.2612794e-09, 3.2828538e-10),
}  # fmt: skip


def rows(d9, d13, d21, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (73.752, 5.38, 1.51633),  # 1
        (1270.6, 0.5, None),
        (44.433, 2.0, 1.6516),
        (20.085, 5.74, None),
        (235.594, 1.4, 1.79952),  # 5
        (24.412, 3.12, None),
        (131.127, 3.58, 1.80518),
        (-61.913, 1.3, 1.56384),
        (45.028, d9, None),
        (68.033, 2.7, 1.83481),  # 10
        (-157.886, 25.2, None),
        (29.651, 4.25, 1.56384),
        (-35.417, d13, None),
        (-38.438, 1.0, 1.68893),
        (-30.502, 0.2, None),  # 15
        (-30.49, 1.3, 1.84666),
        (47.855, 0.67, None),
        (153.294, 3.49, 1.60311),
        (-32.41, 0.75, None),
        (-22.322, 3.63, 1.80518),  # 20
        (-17.714, d21, None),
        (0.0, 3.0, None),
        (0.0, d23, None),  # 23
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
