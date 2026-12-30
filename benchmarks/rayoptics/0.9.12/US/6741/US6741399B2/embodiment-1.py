"""Zoom lens, 10 elements, 7.99 to 58.97 mm, f/2.9 to 3.11. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.4  # no value depends on it

POSITIONS = {  # d5, d10, d13, d18, d20
    1: (1.0, 26.649, 9.713, 18.074, 0.001211),
    2: (14.842, 12.807, 5.181, 22.606, 0.000506),
    3: (24.86, 2.788, 5.804, 21.982, 0.002901),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-0.1964840852, -1.320198156e-05, -6.449070872e-06, 2.128593676e-07, -4.134684466e-09),
    13: (0.0, 1.545664698e-05, -7.272509553e-06, 2.497520223e-07, -4.531561882e-09),
    18: (-1.3184336782, -0.0004201494996, -2.214633189e-06, -7.30155336e-08, -7.908777967e-11),
}  # fmt: skip


def rows(d5, d10, d13, d18, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (58.1612, 1.5, 1.84666),  # 1
        (33.181, 5.87, 1.48749),
        (-305.0649, 0.1, None),
        (32.6423, 4.16, 1.713),
        (145.0819, d5, None),  # 5
        (-2531.09, 0.91, 1.883),
        (9.6159, 4.32925, None),
        (-24.5502, 0.81, 1.51823),
        (11.221, 2.84, 1.84666),
        (54.4711, d10, None),  # 10
        (0.0, 0.5, None),
        (19.4008, 1.8, 1.50869),
        (0.0, d13, None),
        (13.6465, 1.8, 1.84666),
        (7.79, 3.75, 1.48749),  # 15
        (-29.1202, 2.49829, None),
        (-6.9234, 1.66, 1.50869),
        (-6.5822, d18, None),
        (0.0, 1.05, 1.5168),
        (0.0, d20, None),  # 20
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
