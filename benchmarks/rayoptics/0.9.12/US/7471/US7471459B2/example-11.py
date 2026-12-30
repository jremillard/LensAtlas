"""Zoom lens, 6 elements, 5.53 to 16.036 mm, f/3.48 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.28  # no value depends on it

POSITIONS = {  # d4, d9, d11
    1: (12.2, 2.5, 4.47),
    2: (4.63, 3.01, 7.38),
    3: (0.95, 2.5, 12.1),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.788, 0.000588309, 1.25094e-05, -6.84764e-08, 1.92475e-09),
    3: (0.0, 2.80805e-10, 7.99547e-07, -3.58622e-12, 0.0),
    6: (-1.016, 0.00219556, 9.52058e-05, 2.20537e-06, -7.19757e-08),
    9: (0.0, 0.00649949, 0.000651196, 8.1988e-05, 1.62716e-05),
    10: (0.0, -8.1644e-11, 4.00208e-05, 1.51332e-05, 2.94028e-06),
    11: (0.0, 7.72945e-07, 5.03191e-05, -1.14557e-05, 4.64487e-06),
}  # fmt: skip


def rows(d4, d9, d11):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (31.493, 1.0, 1.8061),  # 1
        (4.015, 1.36, None),
        (6.467, 1.8, 1.84666),
        (13.95, d4, None),
        (0.0, -0.45, None),  # 5
        (3.743, 1.3, 1.7432),
        (20.976, 0.5, 1.71736),
        (3.002, 2.03, 1.51633),
        (9.297, d9, None),
        (19.045, 1.0, 1.52511),  # 10
        (-241.584, d11, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.42, None),  # 15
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
