"""Zoom lens, 8 elements, 1 to 2.48 mm, f/2.83 to 4.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d13, d19
    1: (3.26, 0.77, 0.400604),
    2: (1.09, 1.86, 0.401759),
    3: (0.51, 2.59, 0.398235),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.0141622, -0.00125909, 0.000431017),
    17: (0.0, 0.0288443, 0.0155249, 0.0166463),
}  # fmt: skip


def rows(d6, d13, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (5.1364, 0.2004, 1.7433),  # 1
        (1.7637, 0.6389, None),
        (20.1622, 0.1754, 1.6968),
        (1.9267, 0.1503, None),
        (2.8657, 0.4259, 1.84666),  # 5
        (12.4953, d6, None),
        (0.0, 0.1002, None),
        (1.0517, 0.4259, 1.834),
        (-96.0772, 0.0401, None),
        (-3.8744, 0.1253, 1.80518),  # 10
        (0.9252, 0.1152, None),
        (2.0564, 0.3507, 1.72),
        (-2.9654, d13, None),
        (-2.4945, 0.1253, 1.69895),
        (-7.1105, 0.0326, None),  # 15
        (2.5129, 0.476, 1.6779),
        (-5.0857, 0.2505, None),
        (0.0, 0.8769, 1.51633),
        (0.0, d19, None),  # 19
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
