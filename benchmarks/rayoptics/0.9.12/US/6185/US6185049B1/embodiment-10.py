"""Zoom lens, 5 elements, 23.18 to 65.14 mm, f/5.9 to 11.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9, d11
    1: (1.807, 8.238, 7.833913),
    2: (6.842, 3.202, 24.815948),
    3: (9.08, 0.965, 42.607364),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    6: (0.0, -0.00071964299, -0.00021529677, 2.1194172e-05, -5.4435238e-06, 5.9325118e-07, 0.0, 0.0),
    7: (0.0, 0.00087786034, -0.00020876181, 3.7951359e-06, 1.7891663e-06, -1.6414559e-07, 0.0, 0.0),
    10: (-10.8199, -0.0010986446, 3.0840668e-05, -9.9483928e-07, 3.5902939e-08, -9.1606474e-10, 1.2496043e-11, -6.7621016e-14),
    11: (0.0, -0.00040846887, 4.8209042e-06, 5.7483747e-08, -3.104582e-09, 4.6677494e-11, -3.2091878e-13, 8.6090819e-16),
}  # fmt: skip


def rows(d4, d9, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (-80.908, 1.0, 1.84666),  # 1
        (126.494, 0.1, None),
        (10.346, 1.999, 1.522),
        (46.477, d4, None),
        (0.0, 1.3, None),  # 5
        (46.512, 1.05, 1.522),
        (23.655, 1.3, None),
        (-10.0, 2.3, 1.6779),
        (-5.646, d9, None),
        (-11.882, 1.1, 1.522),  # 10
        (29.931, d11, None),  # 11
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
