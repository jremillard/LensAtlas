"""Zoom lens, 11 elements, 36.2 to 97.8 mm, f/4.3 to 8.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d15, d20
    1: (3.913, 13.284, 8.252145),
    2: (10.411, 6.786, 24.70427),
    3: (14.787, 2.41, 46.53158),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    10: (0.0, -0.00037035, 6.8474e-07, -1.3033e-07, 2.0092e-10, 9.6592e-13),
    16: (0.0, 4.5722e-05, 6.0189e-08, -3.0351e-09, 6.8773e-11, -4.2398e-13),
}  # fmt: skip


def rows(d5, d15, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (53.788, 1.468, 1.84666),  # 1
        (32.095, 2.739, 1.5168),
        (84.928, 0.147, None),
        (17.407, 3.131, 1.5168),
        (54.772, d5, None),  # 5
        (-30.314, 0.981, 1.7545),
        (11.162, 1.029, None),
        (11.971, 1.5, 1.84666),
        (28.636, 1.352, None),
        (148.011, 1.468, 1.4914),  # 10
        (-23.895, 0.561, None),
        (-32.446, 0.978, 1.84666),
        (53.706, 1.163, None),
        (43.785, 2.5, 1.67),
        (-10.737, d15, None),  # 15
        (-49.526, 2.2, 1.5834),
        (-39.566, 3.0, None),
        (-14.792, 1.174, 1.781),
        (76.905, 3.4, 1.80518),
        (-241.538, d20, None),  # 20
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
