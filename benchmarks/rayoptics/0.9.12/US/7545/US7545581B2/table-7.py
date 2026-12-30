"""Zoom projection lens, 14 elements, 15.94 to 30.95 mm, f/2.29 to 3.48. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12  # not given in the patent
EPD = 0.8  # no value depends on it

POSITIONS = {  # d11, d23, d25
    1: (22.99, 34.0, 3.123569),
    2: (7.85, 47.89, 3.113977),
    3: (1.05, 59.99, 3.10652),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-101.777, 6.56382e-05, -2.45691e-07, 1.97656e-09, -9.49186e-12, 2.59585e-14),
    18: (-125.077, 7.31679e-06, 7.06823e-08, -2.01302e-10, 0.0, 0.0),
}  # fmt: skip


def rows(d11, d23, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (81.168, 2.04, 1.80139),  # 1
        (14.893, 4.95, None),
        (-46.474, 1.8, 1.8042),
        (19.087, 7.85, 1.7495),
        (-40.355, 2.61, None),  # 5
        (-13.093, 3.03, 1.7433),
        (-27.949, 0.2, None),
        (617.943, 4.14, 1.8042),
        (-25.015, 0.72, None),
        (-21.236, 2.0, 1.48749),  # 10
        (-67.685, d11, None),
        (27.15, 5.65, 1.497),
        (-82.549, 0.2, None),
        (38.026, 6.0, 1.48749),
        (169.85, 3.64, None),  # 15
        (-29.711, 1.64, 1.8042),
        (18.448, 5.23, 1.58313),
        (-100.913, 0.2, None),
        (39.634, 5.66, 1.58913),
        (-25.354, 1.4, None),  # 20
        (-466.519, 3.77, 1.8042),
        (18.334, 6.0, 1.48749),
        (-49.746, d23, None),
        (50.919, 3.0, 1.72),
        (0.0, d25, None),  # 25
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
