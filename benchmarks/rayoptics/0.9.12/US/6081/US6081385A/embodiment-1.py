"""Zoom lens, 14 elements, 22.75 to 155.4 mm, f/4.6 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d14, d21, d27
    1: (1.3, 15.023, 4.975, 32.9972),
    2: (20.851, 7.869, 1.509, 49.06188),
    3: (33.939, 1.2, 0.7, 63.44394),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    7: (0.0, 5.3919477e-06, 1.297748e-08, -9.278502e-10, 9.0916534e-12, -3.0151659e-14),
    21: (0.0, 3.0616607e-05, 4.0057328e-09, 1.8051696e-09, -1.7647138e-11, 3.7134339e-14),
    24: (0.0, -5.2277831e-06, -1.9537092e-06, 7.023134e-08, -1.5680965e-09, 1.3290194e-11),
    25: (0.0, 6.4498729e-05, -1.3743911e-06, 5.3064396e-08, -1.2302255e-09, 1.0915068e-11),
}  # fmt: skip


def rows(d6, d14, d21, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (73.568, 0.85, 1.8335),  # 1
        (49.103, 0.01, 1.514),
        (49.103, 6.832, 1.60311),
        (-742.782, 0.1, None),
        (36.14, 4.004, 1.4931),  # 5
        (78.445, d6, None),
        (63.075, 0.85, 1.76743),
        (10.845, 4.368, None),
        (-29.83, 0.85, 1.7545),
        (45.558, 0.1, None),  # 10
        (23.778, 2.289, 1.8335),
        (-98.341, 3.039, None),
        (-18.837, 0.85, 1.7545),
        (-48.517, d14, None),
        (0.0, 0.1, None),  # 15
        (21.882, 2.646, 1.51823),
        (-51.514, 0.1, None),
        (18.481, 6.29, 1.48749),
        (-115.253, 0.298, None),
        (-45.228, 0.85, 1.84666),  # 20
        (42.654, d21, None),
        (19.223, 3.007, 1.51742),
        (-20.911, 0.424, None),
        (-112.331, 0.85, 1.76743),
        (21.983, 5.719, None),  # 25
        (45.478, 1.277, 1.67339),
        (123.643, d27, None),  # 27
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
