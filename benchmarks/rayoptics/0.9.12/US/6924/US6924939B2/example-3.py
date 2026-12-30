"""Zoom lens, 8 elements, 5.53 to 15.81 mm, f/2.88 to 5.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.28  # no value depends on it

POSITIONS = {  # d4, d10, d12, d14, d16
    1: (14.17, 2.93, 2.07, 0.62, 1.641474),
    2: (5.55, 3.88, 6.17, 0.62, 1.621521),
    3: (1.61, 2.67, 12.41, 0.62, 1.607751),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.41583, 0.000976072, -9.03089e-08, -6.9895e-08, -6.63746e-10),
    6: (0.0, -0.000338751, -6.68862e-06, -9.09232e-07, 5.06617e-08),
    10: (0.0, 0.00114242, 8.25156e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d10, d12, d14, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (387.456, 1.3, 1.80238),  # 1
        (4.546, 1.34, None),
        (7.799, 2.0, 1.84666),
        (30.0, d4, None),
        (0.0, 0.7, None),  # 5
        (6.131, 1.7, 1.74013),
        (-41.065, 0.54, None),
        (13.978, 2.04, 1.804),
        (-7.162, 0.7, 1.83243),
        (4.823, d10, None),  # 10
        (25.496, 1.2, 1.772499),
        (9164.339, d12, None),
        (26.209, 1.2, 1.805181),
        (-41.698, d14, None),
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
