"""Zoom lens, 19 elements, 7.27244 to 74.70039 mm, f/2.8 to 3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 0.36  # no value depends on it

POSITIONS = {  # d6, d14, d17, d22, d25, d30, d37
    1: (1.36006, 52.28998, 17.27794, 1.5, 6.18489, 2.397, -1.28802e-05),
    2: (31.15403, 11.32834, 8.92919, 6.44912, 5.46432, 6.509, -0.0002951947),
    3: (59.61613, 1.70314, 1.02608, 16.47111, 6.07561, 3.827, 0.0002170942),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, 3.54e-06, -7.6377e-09, 4.0209e-11),
    16: (0.0, -4.0343e-07, 2.7672e-08, -2.538e-10),
    18: (0.0, -2.6388e-05, -1.7329e-09, -1.6305e-10),
    27: (0.0, -3.4938e-06, -5.9935e-09, -2.8356e-10),
}  # fmt: skip


def rows(d6, d14, d17, d22, d25, d30, d37):
    """Surfaces 1 to 37: radius (0 is flat), thickness, index."""
    return [
        (85.6717, 2.6, 1.84666),  # 1
        (61.4682, 0.1, None),
        (61.7093, 7.75, 1.497),
        (391.3879, 0.2, None),
        (71.812, 5.85, 1.60311),  # 5
        (318.2499, d6, None),
        (360.3572, 1.8, 1.816),
        (18.877, 5.9565, None),
        (-91.8447, 1.1, 1.734),
        (33.5783, 5.2551, None),  # 10
        (-31.3548, 1.2, 1.713),
        (48050.0, 0.15, None),
        (97.584, 6.2516, 1.69895),
        (-27.8035, d14, None),
        (-275.066, 1.8, 1.78472),  # 15
        (268.7641, 1.0, None),
        (0.0, d17, None),
        (18.6304, 5.6253, 1.497),
        (-57.6238, 0.1774, None),
        (34.9774, 1.141, 1.8044),  # 20
        (14.9385, 4.3, 1.497),
        (4295.3319, d22, None),
        (-226.383, 0.9, 1.51633),
        (11.9132, 3.6481, 1.84666),
        (15.2759, d25, None),  # 25
        (54.3162, 3.313, 1.497),
        (-51.5747, 0.15, None),
        (49.4131, 5.2625, 1.60311),
        (-13.1129, 0.85, 1.84666),
        (-36.5139, d30, None),  # 30
        (0.0, 16.0, 1.51633),
        (0.0, 1.0, None),
        (0.0, 2.6, 1.54771),
        (0.0, 1.0, None),
        (0.0, 0.75, 1.51633),  # 35
        (0.0, 1.24, None),
        (0.0, d37, None),  # 37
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
