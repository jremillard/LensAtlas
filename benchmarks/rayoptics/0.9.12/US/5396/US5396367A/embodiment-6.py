"""Zoom lens, 10 elements, 4.766 to 46.756 mm, f/1.854 to 2.714. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11  # not given in the patent
EPD = 0.24  # no value depends on it

POSITIONS = {  # d5, d10, d14, d17, d19
    1: (0.8, 14.536, 5.708, 2.011, 3.916935),
    2: (10.613, 4.723, 1.229, 6.49, 3.884573),
    3: (13.356, 1.98, 4.613, 3.106, 3.904117),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (-0.897657, -9.3807e-05, -1.90203e-06, 1.40979e-07, -3.98412e-09),
    12: (-4.56501, 0.00010783, -5.38185e-06, 2.75671e-07, -7.14998e-09),
    17: (8.31235, 0.000275578, 7.19498e-06, -3.28682e-07, 1.03774e-08),
}  # fmt: skip


def rows(d5, d10, d14, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (41.099, 0.9, 1.80518),  # 1
        (18.52, 5.1, 1.58913),
        (-62.45, 0.12, None),
        (14.908, 2.7, 1.60311),
        (38.64, d5, None),  # 5
        (38.64, 0.6, 1.7725),
        (5.694, 2.13, None),
        (-6.668, 0.8, 1.66547),
        (6.668, 1.9, 1.79927),
        (82.608, d10, None),  # 10
        (7.437, 3.2, 1.60602),
        (-16.418, 1.29, None),
        (34.28, 0.6, 1.80518),
        (8.417, d14, None),
        (9.268, 0.8, 1.80518),  # 15
        (6.116, 2.9, 1.60602),
        (-26.443, d17, None),
        (0.0, 4.0, 1.51633),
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
