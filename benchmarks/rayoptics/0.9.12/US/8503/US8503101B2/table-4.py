"""Zoom lens, 10 elements, 1.8 to 106.86 mm, f/2.06 to 6.09. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.09  # no value depends on it

POSITIONS = {  # d5, d12, d15, d18, d20
    1: (0.39, 21.83, 9.59, 6.45, 2.16846),
    2: (16.38, 5.84, 3.63, 12.42, 2.16414),
    3: (20.38, 1.84, 13.99, 2.05, 2.15342),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (0.216118, 0.000469607, 4.90912e-05, 1.7315e-07, 2.61798e-08),
    15: (6.98905, 0.00087832, 4.01259e-05, 2.6551e-06, -3.49292e-08),
    16: (0.505978, -0.000242671, -1.55001e-07, 1.08712e-07, -3.39122e-09),
}  # fmt: skip


def rows(d5, d12, d15, d18, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (44.181, 1.0, 2.0033),  # 1
        (17.248, 4.44, 1.497),
        (-132.579, 0.15, None),
        (19.107, 3.4, 1.83481),
        (243.367, d5, None),  # 5
        (36.854, 0.5, 2.0033),
        (3.577, 1.96, None),
        (-10.894, 0.5, 2.0033),
        (45.665, 0.1, None),
        (8.141, 1.8, 1.94595),  # 10
        (-10.321, 0.5, 1.883),
        (18.318, d12, None),
        (0.0, 0.15, None),
        (9.562, 1.36, 1.58313),
        (43.182, d15, None),  # 15
        (16.444, 2.44, 1.58313),
        (-5.903, 0.5, 1.94595),
        (-8.738, d18, None),
        (0.0, 1.89, 1.51633),
        (0.0, d20, None),  # 20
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
