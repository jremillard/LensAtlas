"""Zoom lens, 17 elements, 29.38 to 131.197 mm, f/4.65 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d14, d18, d24, d34
    1: (0.904, 17.823, 14.056, 4.254, 41.138313),
    2: (12.679, 10.215, 5.871, 2.808, 63.965961),
    3: (29.395, 4.538, 1.0, 1.0, 84.26487),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    33: (0.0, -8.3026e-06, 9.8872e-09, 7.1973e-12, -3.7318e-14),
}  # fmt: skip


def rows(d6, d14, d18, d24, d34):
    """Surfaces 1 to 34: radius (0 is flat), thickness, index."""
    return [
        (233.1567, 1.1, 1.80518),  # 1
        (84.7808, 0.875, None),
        (86.3229, 6.77, 1.6583),
        (-266.1219, 0.12, None),
        (48.9011, 5.03, 1.497),  # 5
        (147.8481, d6, None),
        (173.1009, 1.1, 1.834),
        (21.9907, 5.1848, None),
        (-204.559, 1.1, 1.83481),
        (47.4266, 0.15, None),  # 10
        (34.798, 3.85, 1.84666),
        (-263.9791, 0.626, None),
        (-147.2674, 1.1, 1.713),
        (99.1773, d14, None),
        (-18.8414, 1.1, 1.58267),  # 15
        (74.7264, 2.35, 1.80518),
        (-43.9649, 1.65, None),
        (0.0, d18, None),
        (93.5083, 3.09, 1.618),
        (-76.6339, 0.12, None),  # 20
        (31.9577, 5.75, 1.51823),
        (-38.6803, 0.415, None),
        (-35.8991, 1.85, 1.80518),
        (253.1831, d24, None),
        (39.6199, 7.6, 1.51602),  # 25
        (-66.0525, 1.9955, None),
        (39.811, 1.25, 1.83481),
        (18.8041, 0.811, None),
        (23.4837, 4.0, 1.617),
        (-5089.7024, 0.75, None),  # 30
        (-209.405, 5.6, 1.56732),
        (-21.3935, 0.1617, None),
        (-21.3862, 1.35, 1.788),
        (214.7829, d34, None),  # 34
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
