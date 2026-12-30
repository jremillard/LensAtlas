"""Zoom lens, 7 elements, 5.1 to 24.44 mm, f/3.5 to 7.03. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.26  # no value depends on it

POSITIONS = {  # d6, d12, d14
    1: (11.3, 0.98, 3.88),
    2: (6.32, 15.64, 1.55),
    3: (0.35, 33.32, 0.4),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.00124966, -1.80834e-05, 1.65562e-07),
    2: (0.054, 0.000276695, 1.23601e-05, -3.91111e-07),
    5: (0.0, -0.000177183, 5.78325e-06, 2.4614e-07),
    6: (0.0, -9.94457e-05, -7.16642e-09, 4.66973e-07),
    8: (0.0, -0.000495489, -7.16103e-06, 0.0),
    9: (0.0, 0.000226216, 0.0, 0.0),
    14: (0.0, 0.000684926, -1.51451e-06, 0.0),
    15: (0.0, -0.000741285, 1.80025e-05, 0.0),
}  # fmt: skip


def rows(d6, d12, d14):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (-9.089, 0.97, 1.57099),  # 1
        (10.418, 1.79, None),
        (0.0, 7.0, 1.883),
        (0.0, 0.3, None),
        (27.738, 1.65, 1.80486),  # 5
        (-245.969, d6, None),
        (0.0, 0.7, None),
        (6.094, 2.35, 1.4971),
        (-19.599, 0.11, None),
        (11.31, 3.49, 1.76182),  # 10
        (27.648, 0.4, 1.84666),
        (4.463, d12, None),
        (12.547, 2.84, 1.4971),
        (-9.246, d14, None),
        (-20.0, 0.61, 1.5311),  # 15
        (-20.0, 0.35, None),
        (0.0, 0.3, 1.51633),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.37, None),  # 20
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
