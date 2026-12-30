"""Projection zoom lens, 15 elements, 22.48 to 46.74 mm, f/1.99 to 2.58. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d13, d15, d20, d25
    1: (30.046, 23.079, 2.179, 14.727, 1.0, 0.8),
    2: (4.948, 1.0, 25.915, 4.012, 15.0, 20.757),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    3: (-0.857, -3.506689e-05, 4.174401e-08, -2.775328e-11, 3.658176e-15, 5.401274e-19, 3.64858e-21, 6.878197e-25, 5.831342e-28, -4.975566e-30),
    4: (-0.93, -4.304864e-05, 5.571541e-08, -4.481662e-11, 1.129537e-14, 1.986394e-18, 8.41904e-22, 3.280987e-24, -9.961047e-27, 2.461402e-31),
    16: (1.968, 2.914886e-07, 3.273176e-10, 4.377748e-10, -5.020649e-12, 4.665867e-14, -1.367595e-16, 9.483554e-29, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d11, d13, d15, d20, d25):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (125.915, 2.0, 1.6277),  # 1
        (36.286, 0.502, None),
        (18.568, 3.0, 1.535),
        (14.233, 15.009, None),
        (-231.919, 2.0, 1.497),  # 5
        (72.737, d6, None),
        (445.598, 3.339, 1.7443),
        (-240.461, 0.8, None),
        (65.72, 8.839, 1.7681),
        (-88.457, 1.2, 1.7869),  # 10
        (-312.433, d11, None),
        (41.848, 6.987, 1.497),
        (-379.14, d13, None),
        (-150.238, 1.5, 1.524),
        (37.195, d15, None),  # 15
        (-25.407, 1.4, 1.5831),
        (-62.451, 0.986, None),
        (1431.814, 1.2, 1.7716),
        (63.162, 6.687, 1.497),
        (-21.674, d20, None),  # 20
        (-33.338, 1.2, 1.769),
        (56.312, 5.693, 1.497),
        (-89.414, 0.5, None),
        (220.449, 7.275, 1.7791),
        (-40.467, d25, None),  # 25
        (64.225, 6.335, 1.497),
        (-176.12, 5.1, None),
        (0.0, 35.54, 1.5168),
        (0.0, 10.36, None),  # 29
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
print(json.dumps(out))
