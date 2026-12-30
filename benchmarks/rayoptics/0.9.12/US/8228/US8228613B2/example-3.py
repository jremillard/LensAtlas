"""Projection zoom lens, 16 elements, 9.77 to 12.64 mm, f/1.7 to 1.87. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18  # not given in the patent
EPD = 0.49  # no value depends on it

POSITIONS = {  # d10, d14, d18, d28, d32
    1: (23.335, 8.503, 8.528, 0.5, 0.1111228),
    2: (17.496, 11.427, 5.442, 6.5, 0.07408776),
    3: (13.051, 14.926, 1.0, 11.897, 0.04029306),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 7.8029935e-06, -5.2819701e-09, 3.3618896e-12, -1.2136942e-15, 2.3568854e-19),
    2: (0.0, 4.0133673e-06, -3.3369476e-09, -2.9878183e-12, 2.9973137e-15, -7.2897925e-19),
    9: (0.0, -2.5999802e-05, 3.215193e-08, -4.1716969e-11, 6.9999815e-14, -5.6763886e-17),
    10: (0.0, -2.8364225e-05, 2.9684241e-08, -1.6737442e-11, -1.6387514e-14, 4.185269e-17),
}  # fmt: skip


def rows(d10, d14, d18, d28, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, index."""
    return [
        (250.9682, 5.8, 1.491),  # 1
        (54.3304, 16.285, None),
        (289.4217, 1.64, 1.79952),
        (22.8386, 13.894, None),
        (-52.5884, 1.668, 1.48749),  # 5
        (49.4984, 4.352, None),
        (143.5493, 5.197, 1.834),
        (-79.0142, 2.514, None),
        (58.7539, 3.4, 1.491),
        (35.4363, d10, None),  # 10
        (50.8707, 4.666, 1.71467),
        (-124.4893, 0.417, None),
        (44.7495, 2.649, 1.74328),
        (118.6956, d14, None),
        (-125.2225, 1.4, 1.71296),  # 15
        (19.9689, 0.5, None),
        (20.403, 6.046, 1.48744),
        (-79.6796, d18, None),
        (32.7472, 1.14, 1.84666),
        (21.9464, 1.33, None),  # 20
        (75.5232, 5.445, 1.48749),
        (-14.7996, 1.54, 1.834),
        (-74.9823, 1.517, None),
        (-45.5751, 1.54, 1.834),
        (84.5007, 4.878, 1.497),  # 25
        (-28.798, 0.2, None),
        (113.736, 6.862, 1.497),
        (-25.7468, d28, None),
        (55.7885, 4.366, 1.80498),
        (-217.5201, 12.74, None),  # 30
        (0.0, 25.5, 1.51633),
        (0.0, d32, None),  # 32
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
