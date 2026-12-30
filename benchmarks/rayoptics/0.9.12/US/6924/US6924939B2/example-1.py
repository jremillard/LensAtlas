"""Zoom lens, 8 elements, 5.32 to 15.2 mm, f/2.88 to 5.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.27  # no value depends on it

POSITIONS = {  # d4, d10, d12, d14, d16
    1: (14.28, 2.91, 2.0, 0.62, 1.646654),
    2: (5.53, 3.74, 6.11, 0.62, 1.640183),
    3: (1.62, 2.68, 12.12, 0.62, 1.621554),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.867613, 0.00025025, 1.03877e-06, 7.73766e-08, -5.19641e-09),
    6: (0.0, -0.000309633, -9.90952e-06, -1.5996e-07, -8.23968e-09),
    10: (0.0, 0.00125335, 9.57326e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d10, d12, d14, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (261.0, 1.3, 1.80238),  # 1
        (4.511, 1.45, None),
        (7.97, 2.0, 1.84666),
        (30.0, d4, None),
        (0.0, 0.7, None),  # 5
        (6.02, 1.7, 1.74013),
        (-56.295, 0.55, None),
        (12.788, 1.9, 1.806098),
        (-10.655, 0.7, 1.83243),
        (4.732, d10, None),  # 10
        (22.423, 1.2, 1.696797),
        (8266.268, d12, None),
        (24.797, 1.2, 1.72825),
        (-34.226, d14, None),
        (0.0, 2.3, 1.51633),  # 15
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
