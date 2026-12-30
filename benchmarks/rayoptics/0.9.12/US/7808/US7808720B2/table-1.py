"""Zoom lens, 6 elements, 6.2 to 18.6 mm, f/2.7 to 5.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.31  # no value depends on it

POSITIONS = {  # d4, d10, d12, d16
    1: (10.53, 3.52, 2.14, 0.602467),
    2: (3.91, 8.41, 1.55, 0.612376),
    3: (0.2, 15.01, 1.0, 0.627405),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 0.00027479, -3.1671e-05, 2.806e-06, -7.7068e-08),
    4: (0.0, -0.00026778, -3.2889e-05, 2.603e-06, -9.4634e-08),
    6: (-1.0, -5.2635e-05, 1.7932e-05, 1.6325e-06, 0.0),
    7: (0.0, 0.00020577, 1.9325e-05, 2.0812e-06, 0.0),
    11: (0.0, 0.00043419, -2.6883e-05, 3.4549e-08, 0.0),
    12: (0.0, 0.00091685, -6.0841e-05, 8.1185e-07, 0.0),
}  # fmt: skip


def rows(d4, d10, d12, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (666.732, 0.7, 1.744),  # 1
        (5.613, 1.42, None),
        (12.029, 1.8, 1.6061),
        (-119.201, d4, None),
        (0.0, 0.2, None),  # 5
        (6.101, 1.5, 1.69003),
        (-28.949, 0.1, None),
        (9.274, 1.5, 1.7725),
        (-9.274, 1.58, 1.69895),
        (3.26, d10, None),  # 10
        (17.199, 1.9, 1.54358),
        (-13.442, d12, None),
        (0.0, 0.3, 1.51633),
        (0.0, 0.51, None),
        (0.0, 0.5, 1.51633),  # 15
        (0.0, d16, None),  # 16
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
