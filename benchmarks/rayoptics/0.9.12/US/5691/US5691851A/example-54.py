"""Zoom lens, 10 elements, 28.7 to 101.14 mm, f/3.5 to 9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d6, d9, d12, d15, d18
    1: (1.32, 10.84, 1.84, 2.57, 12.92, 8.371243),
    2: (1.6, 7.5, 5.07, 5.19, 4.81, 31.77973),
    3: (3.5, 0.79, 6.75, 6.95, 0.81, 68.15227),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (4.37101, -1.10863e-06, -2.79493e-09, 9.80348e-09),
    15: (-2.61082, -6.0047e-05, 1.9863e-07, -9.07033e-10),
    16: (0.903869, 2.939e-05, 6.78396e-08, 3.91359e-11),
}  # fmt: skip


def rows(d2, d6, d9, d12, d15, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (-474.441, 2.3, 1.51633),  # 1
        (-86.318, d2, None),
        (-53.852, 1.3, 1.48749),
        (20.545, 0.43, None),
        (19.938, 2.2, 1.84666),  # 5
        (28.569, d6, None),
        (13.552, 0.9, 1.84666),
        (11.028, 3.4, 1.48749),
        (-54.664, d9, None),
        (0.0, 1.3, None),  # 10
        (-19.884, 3.34, 1.80518),
        (-99.255, d12, None),
        (-535.2, 1.1, 1.84666),
        (56.062, 4.8, 1.8044),
        (-15.486, d15, None),  # 15
        (-20.343, 1.5, 1.6779),
        (41.355, 2.4, 1.84666),
        (81.462, d18, None),  # 18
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
