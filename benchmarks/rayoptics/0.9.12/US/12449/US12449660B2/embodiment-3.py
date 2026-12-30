"""Headset eyepiece, 4 elements, 30.44 to 28.02 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d18
    1: (13.662, 0.5),
    2: (3.469, 10.694),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (0.0, -3.0459e-05, 2.133e-07, -1.4594e-09, 6.7669e-12, -1.8937e-14, 2.8369e-17, -1.7346e-20),
    3: (-4.6146, -4.1028e-05, 5.2651e-07, -2.4409e-09, 5.204e-12, -4.1224e-15, 0.0, 0.0),
    4: (0.0, -3.5348e-05, 1.8735e-07, -8.7176e-10, 2.5943e-12, -4.737e-15, 4.8445e-18, -2.0634e-21),
    9: (-14.168, -1.1243e-05, 1.5013e-08, -1.3717e-11, 3.2206e-15, 0.0, 0.0, 0.0),
    10: (-18.292, -6.1588e-07, 6.9116e-10, -3.4429e-12, 1.0949e-14, -2.0675e-17, 1.9312e-20, -7.0858e-24),
    11: (-14.168, -1.1243e-05, 1.5013e-08, -1.3717e-11, 3.2206e-15, 0.0, 0.0, 0.0),
    17: (-14.168, -1.1243e-05, 1.5013e-08, -1.3717e-11, 3.2206e-15, 0.0, 0.0, 0.0),
    18: (-18.292, -6.1588e-07, 6.9116e-10, -3.4429e-12, 1.0949e-14, -2.0675e-17, 1.9312e-20, -7.0858e-24),
}  # fmt: skip


def rows(d4, d18):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (0.0, 12.0, None),  # 1
        (96.503, 5.0, 1.545),
        (-45.015, 3.493, 1.657),
        (-110.5, d4, None),
        (0.0, 0.1, 1.533),  # 5
        (0.0, 0.1, 1.533),
        (0.0, 0.1, 1.533),
        (0.0, 8.779, 1.545),
        (-95.417, 2.1, 1.657),
        (-108.941, -2.1, "mirror"),  # 10
        (-95.417, -8.779, 1.545),
        (0.0, -0.1, 1.533),
        (0.0, -0.1, 1.533),
        (0.0, 0.1, "mirror"),
        (0.0, 0.1, 1.533),  # 15
        (0.0, 8.779, 1.545),
        (-95.417, 2.1, 1.657),
        (-108.941, d18, None),
        (0.0, 0.1, 1.533),  # 19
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
        glass = ["REFL"] if index == "mirror" else [index] if index else []
        sm.add_surface([radius, thickness, *glass])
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
print(json.dumps(out))
