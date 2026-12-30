"""Zoom lens, 7 elements, 3 to 9 mm, f/2.8 to 5.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.15  # no value depends on it

POSITIONS = {  # d4, d10, d12, d14, d16
    1: (7.91, 0.24, 2.12, 1.01, 0.72689),
    2: (3.24, 2.88, 2.25, 1.07, 0.727919),
    3: (0.91, 6.07, 4.11, 0.18, 0.724712),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.565, -0.000129926, 0.00010559, -7.93901e-06, 2.72375e-07),
    6: (-0.137, -0.00131726, -0.000141891, 6.88204e-05, -1.74013e-05),
    8: (-1.367, -0.00160327, -0.000135433, 0.0, 0.0),
    12: (0.0, 0.0017253, 2.23148e-05, 0.0, 0.0),
    14: (-14.842, -0.000174997, 2.64295e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d10, d12, d14, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (-235.855, 0.6, 1.6935),  # 1
        (3.549, 1.59, None),
        (6.625, 0.91, 1.84666),
        (12.436, d4, None),
        (0.0, 0.1, None),  # 5
        (3.797, 1.06, 1.6935),
        (-17.794, 0.1, None),
        (7.931, 0.78, 1.788),
        (-4.713, 0.6, 1.68893),
        (2.574, d10, None),  # 10
        (4.259, 0.66, 1.497),
        (6.233, d12, None),
        (0.0, 0.79, 1.7432),
        (-8.029, d14, None),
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
