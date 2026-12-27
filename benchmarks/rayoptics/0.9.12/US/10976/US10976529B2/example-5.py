"""US10976529B2/example-5: zoom lens, 30 elements, 9.297 to 715.835 mm, f/1.76 to 3.64. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 31

POSITIONS = {  # focal length, F-number, d10, d20, d22, d30
    1: (9.297, 1.76, 3.518, 291.184, 1.692, 3.081),
    2: (148.745, 1.76, 166.549, 75.959, 8.952, 48.014),
    3: (715.835, 3.64, 192.258, 4.055, 1.992, 101.169),
}

ASPHERES = {  # surface: K, A3, A4, ... A10
    11: (0.0, -1.8505954e-21, 4.0660287e-07, -6.479624e-09, 8.4021729e-10, -4.5016908e-11, 4.3463314e-13, 3.5919548e-14, -8.9257498e-16),
    22: (0.0, -7.1721817e-22, 1.6421968e-07, -5.6511999e-09, 1.7414539e-10, 7.4176985e-13, -9.7299399e-14, 1.1281878e-15, -4.4848875e-19),
    26: (0.0, 6.6507804e-22, -2.8081272e-07, -8.0962001e-09, 2.8172499e-10, -1.6052722e-12, -1.0541094e-13, 2.1399424e-15, -1.0917621e-17),
}  # fmt: skip


def rows(d10, d20, d22, d30):
    """Surfaces 1 to 58: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (2242.11178, 4.4, (1.834, 37.16)),  # 1
        (367.01188, 1.81, None),
        (359.46856, 24.553, (1.43387, 95.18)),
        (-621.44619, 32.823, None),
        (368.35084, 15.426, (1.43387, 95.18)),  # 5
        (0.0, 0.12, None),
        (307.37997, 17.988, (1.43387, 95.18)),
        (0.0, 2.942, None),
        (173.03713, 14.261, (1.43875, 94.94)),
        (309.10874, d10, None),  # 10
        (94303.13646, 2.8, (1.90366, 31.31)),
        (57.23672, 8.057, None),
        (-83.30682, 1.6, (2.0033, 28.27)),
        (229.44583, 6.033, None),
        (-63.50207, 1.6, (1.9165, 31.6)),  # 15
        (114.67667, 7.035, (1.89286, 20.36)),
        (-75.98146, 0.12, None),
        (886.27745, 8.458, (1.80518, 25.43)),
        (-46.82158, 1.62, (1.804, 46.58)),
        (2434.25484, d20, None),  # 20
        (171.49141, 9.695, (1.497, 81.54)),
        (-212.09017, d22, None),
        (137.94963, 11.914, (1.437, 95.1)),
        (-172.42266, 2.0, (1.5927, 35.31)),
        (-570.82483, 0.25, None),  # 25
        (189.18907, 9.381, (1.437, 95.1)),
        (-191.31039, 0.12, None),
        (246.82238, 2.0, (1.8, 29.84)),
        (94.71977, 11.983, (1.437, 95.1)),
        (-221.3749, d30, None),  # 30
        (0.0, 4.899, None),  # 31: stop
        (-181.39503, 1.4, (1.7725, 49.6)),
        (61.08763, 0.12, None),
        (44.43583, 4.433, (1.80518, 25.42)),
        (151.65947, 2.073, None),  # 35
        (-185.53885, 1.4, (1.48749, 70.24)),
        (84.07257, 8.897, None),
        (-60.21112, 4.846, (1.8044, 39.59)),
        (63.25976, 9.624, (1.80518, 25.43)),
        (-40.94699, 0.497, None),  # 40
        (-40.24741, 1.4, (1.90366, 31.31)),
        (64.3114, 6.758, (1.65844, 50.88)),
        (-80.3944, 0.12, None),
        (190.44586, 9.0, (1.673, 38.26)),
        (-190.44586, 9.032, None),  # 45
        (194.09993, 15.279, (1.63854, 55.38)),
        (-96.14438, 0.12, None),
        (138.59951, 7.374, (1.90366, 31.31)),
        (40.89512, 1.652, None),
        (42.23419, 7.19, (1.51633, 64.14)),  # 50
        (-67.55907, 0.12, None),
        (67.37728, 5.069, (1.48749, 70.24)),
        (-67.37728, 1.4, (1.91082, 35.25)),
        (0.0, 0.25, None),
        (0.0, 1.0, (1.51633, 64.14)),  # 55
        (0.0, 33.0, (1.60863, 46.6)),
        (0.0, 13.2, (1.51633, 64.14)),
        (0.0, 17.326, None),
    ]


def build(table, epd):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
            )
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = first_order(lens).efl
    # From surface 53, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[52:-1])
    )
print(json.dumps(out))
