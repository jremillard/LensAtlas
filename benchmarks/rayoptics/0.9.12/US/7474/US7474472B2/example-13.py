"""Zoom lens, 6 elements, 8.04 to 22.91 mm, f/1.79 to 2.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.4  # no value depends on it

POSITIONS = {  # d2, d8, d10, d12
    1: (23.22, 5.2, 1.71, 1.58),
    2: (11.29, 4.91, 2.91, 2.27),
    3: (0.4, 12.25, 6.99, 0.76),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 0.000331292, -1.13962e-05, 2.47541e-07, -3.22394e-09, 2.47078e-11, -8.24959e-14),
    2: (0.936, 0.000251032, -7.1257e-06, 7.42959e-08, 0.0, 0.0, 0.0),
    3: (-0.469, -8.90377e-05, -2.70516e-06, 1.3492e-07, -6.48691e-09, 0.0, 0.0),
    4: (0.0, -4.79022e-05, -2.20902e-06, 5.88068e-08, -4.52956e-09, 0.0, 0.0),
    9: (-0.354, -0.000120596, -4.73292e-06, -2.19357e-07, 0.0, 0.0, 0.0),
    10: (0.0, -0.00020208, -1.42932e-05, 0.0, 0.0, 0.0, 0.0),
    12: (0.0, 0.00130109, -2.61566e-05, 1.01606e-06, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d8, d10, d12):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (-24.536, 0.9, 1.43875),  # 1
        (19.004, d2, None),
        (10.959, 2.4, 1.6935),
        (-86.829, 0.8, None),
        (0.0, 0.2, None),  # 5
        (7.563, 2.0, 1.816),
        (11.746, 0.55, 1.92286),
        (5.783, d8, None),
        (8.932, 2.2, 1.59201),
        (28.85, d10, None),  # 10
        (-16.006, 1.0, 1.68893),
        (-19.735, d12, None),
        (0.0, 0.74, 1.54771),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),  # 15
        (0.0, 0.5, None),  # 16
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
