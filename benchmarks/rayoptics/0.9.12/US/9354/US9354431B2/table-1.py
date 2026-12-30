"""Zoom lens, 8 elements, 3.12 to 8.96 mm, f/1.46 to 2.68. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.16  # no value depends on it

POSITIONS = {  # d6, d7, d16
    1: (10.85, 7.62492, 5.3),
    2: (1.70997, 0.757, 12.16701),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, -0.000264394, -3.00424e-06, 1.53817e-07, -9.74013e-09),
    9: (0.0, 0.000459607, -2.83414e-06, 1.39784e-07, -7.99712e-09),
    15: (0.0, -4.95779e-05, -3.54637e-05, -1.30151e-06, -1.54358e-07),
    16: (0.0, 0.000167274, -2.40486e-05, -2.41311e-06, 1.35554e-09),
}  # fmt: skip


def rows(d6, d7, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (24.7127, 0.87384, 1.740999),  # 1
        (7.0844, 4.94307, None),
        (-34.6623, 0.71, 1.740999),
        (9.6216, 1.085, None),
        (11.3517, 2.48716, 1.808095),  # 5
        (44.6049, d6, None),
        (0.0, d7, None),
        (6.9504, 3.98523, 1.496999),
        (-14.9686, 0.11, None),
        (11.7008, 1.75555, 1.729157),  # 10
        (41.0622, 0.71, 1.84666),
        (7.9522, 1.08423, None),
        (11.7204, 1.91508, 1.903664),
        (7.6823, 0.96566, None),
        (10.0989, 2.35275, 1.66955),  # 15
        (-39.4596, d16, None),  # 16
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
print(json.dumps(out))
