"""Zoom lens, 11 elements, 6.41052 to 62.69826 mm, f/2.8208 to 3.6062. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.32  # no value depends on it

POSITIONS = {  # d5, d10, d11, d17, d19
    1: (0.85, 23.58679, 5.09606, 4.20733, 4.88161),
    2: (12.95959, 11.47731, 1.00119, 5.42781, 7.7559),
    3: (22.23615, 2.2, 0.8, 10.92865, 2.45661),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-0.9581, 6.7652e-05, 9.429e-08, 7.837e-09, 0.0),
    18: (0.002, -0.00028798, -2.7305e-06, 8.1674e-08, -1.0557e-08),
    19: (29.8553, -0.00025179, -6.7828e-06, 2.9431e-07, -9.8389e-09),
}  # fmt: skip


def rows(d5, d10, d11, d17, d19):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (45.0101, 1.8, 1.84666),  # 1
        (29.5441, 6.7, 1.48749),
        (-274.6902, 0.1, None),
        (25.578, 4.1, 1.618),
        (79.769, d5, None),  # 5
        (92.3771, 1.1, 1.883),
        (8.1665, 4.3, None),
        (-19.9989, 0.85, 1.51742),
        (10.6201, 3.2, 1.84666),
        (84.7023, d10, None),  # 10
        (0.0, d11, None),
        (7.296, 3.0, 1.58913),
        (-12.9869, 0.7, 1.801),
        (-23.1751, 0.15, None),
        (7.8786, 2.2, 1.497),  # 15
        (-68.1977, 0.7, 1.834),
        (4.7984, d17, None),
        (12.3782, 2.7, 1.58913),
        (-35.1364, d19, None),
        (0.0, 1.2, 1.51633),  # 20
        (0.0, 1.1, 1.54771),
        (0.0, 0.8, None),
        (0.0, 0.75, 1.51633),
        (0.0, 1.2005, None),  # 24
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
