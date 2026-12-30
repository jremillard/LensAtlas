"""Zoom lens, 12 elements, 5.88 to 56.67 mm, f/2.88 to 3.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.29  # no value depends on it

POSITIONS = {  # d5, d12, d20, d23, d25
    1: (0.8, 24.21, 7.12, 2.2, 6.978407),
    2: (17.9, 5.54, 5.73, 7.13, 6.981261),
    3: (23.44, 1.82, 10.23, 2.09, 6.98138),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    14: (-0.0494686, -4.21914e-05, -6.13948e-05, -3.56069e-05, 9.11922e-06, -1.33166e-06, 9.24308e-08, 0.0, -8.07801e-10),
    15: (125.0, 7e-06, -1.4e-05, 5.5e-06, -6e-07, 4.5e-09, 1.1e-09, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d12, d20, d23, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (56.279, 1.2, 1.84666),  # 1
        (28.538, 4.1, 1.48749),
        (-169.292, 0.2, None),
        (24.791, 2.8, 1.772499),
        (72.843, d5, None),  # 5
        (42.549, 0.7, 1.834),
        (6.546, 3.19, None),
        (-19.214, 0.6, 1.806098),
        (38.463, 0.66, None),
        (15.807, 2.5, 1.84666),  # 10
        (-21.435, 0.6, 1.772499),
        (85.662, d12, None),
        (0.0, 1.4, None),
        (9.497, 2.6, 1.583126),
        (-241.418, 2.16, None),  # 15
        (15.564, 0.6, 1.84666),
        (8.552, 0.82, None),
        (54.419, 1.4, 1.48749),
        (-35.119, 1.11, None),
        (0.0, d20, None),  # 20
        (17.183, 2.6, 1.696797),
        (-17.183, 0.6, 1.84666),
        (-76.154, d23, None),
        (0.0, 2.2, 1.51633),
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
