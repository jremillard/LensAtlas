"""Zoom lens, 8 elements, 14.3 to 41.17 mm, f/3.63 to 5.71. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.71  # no value depends on it

POSITIONS = {  # d6, d13, d15
    1: (27.84, 1.44, 10.18),
    2: (12.16, 2.32, 20.26),
    3: (2.44, 4.07, 36.71),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -5.34419e-05, 6.50544e-07, -4.66175e-09),
    4: (0.0, -0.000113249, 5.55538e-07, -6.99697e-09),
    8: (0.0, -2.92183e-05, -8.55319e-08, -6.12894e-09),
    9: (0.0, 7.20769e-05, -1.74406e-07, -6.21813e-09),
    16: (0.0, 7.99281e-07, 2.8399e-07, 3.49115e-10),
    17: (0.0, 9.57808e-06, 2.4807e-07, 5.47588e-10),
}  # fmt: skip


def rows(d6, d13, d15):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (77.954, 1.8, 1.7725),  # 1
        (11.588, 4.36, None),
        (40.602, 2.0, 1.52542),
        (20.867, 2.08, None),
        (27.008, 2.08, 1.84666),  # 5
        (80.482, d6, None),
        (0.0, 1.0, None),
        (15.653, 4.27, 1.58313),
        (-42.316, 2.09, None),
        (77.079, 1.62, 1.80518),  # 10
        (17.333, 1.26, None),
        (285.41, 3.22, 1.497),
        (-14.417, d13, None),
        (68.546, 1.2, 1.62041),
        (25.465, d15, None),  # 15
        (-41.615, 2.36, 1.52542),
        (-28.114, 16.63, None),
        (0.0, 0.3, 1.51633),
        (0.0, 0.4, None),
        (0.0, 0.5, 1.51633),  # 20
        (0.0, 0.53, None),  # 21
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
