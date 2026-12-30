"""Projection lens, 14 elements, 9.69 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.48  # no value depends on it

POSITIONS = {  # d6, d9, d26
    1: (18.46, 20.04, 0.009374932),
    2: (17.11, 21.39, 0.006138168),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (-1.2, 0.00016833179, 1.9321348e-05, -6.1197444e-07, 3.2983337e-09, 1.1479153e-10, -3.5426417e-13, -1.9446689e-14, -1.639494e-16, -3.9411057e-19, 7.9878294e-20, 0.0, 0.0, 0.0, 0.0),
    2: (-4.7978309, 0.00020990905, 9.7605422e-06, -1.0989508e-07, -4.7913099e-09, -6.0890271e-11, 4.5385919e-13, 3.8913996e-14, 6.1967508e-16, 8.1821722e-18, -4.7390034e-19, 0.0, 0.0, 0.0, 0.0),
    18: (-1.0, 0.0, 2.3764948e-05, -4.5455659e-06, 1.2609611e-07, 4.2224246e-08, -3.047946e-09, -2.8454361e-11, 6.2039243e-12, 1.2063677e-14, 1.1616194e-15, 4.0378809e-17, -8.3751689e-18, 5.1619742e-19, -9.9490178e-20),
    19: (-1.0, 0.0, 3.3090058e-05, -4.6900465e-06, 2.8755154e-07, 4.2469918e-09, 7.5823045e-10, -2.2535191e-10, 1.0334968e-11, 1.6398611e-14, 1.3204175e-15, 4.9117093e-17, -4.3161718e-18, -1.0212228e-18, -2.6426786e-20),
}  # fmt: skip


def rows(d6, d9, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (-71.429, 7.0, 1.491),  # 1
        (-356.878, 10.0, None),
        (37.385, 2.2, 1.5168),
        (23.18, 7.21, None),
        (127.183, 1.8, 1.84666),  # 5
        (17.152, d6, None),
        (-25.229, 1.5, 1.60311),
        (30.603, 6.0, 1.62004),
        (-35.987, d9, None),
        (42.395, 3.2, 1.84666),  # 10
        (-357.682, -1.0, None),
        (0.0, 8.8, None),
        (27.61, 1.2, 1.804),
        (17.241, 8.78, 1.48749),
        (-23.691, 1.5, 1.83481),  # 15
        (24.412, 7.89, 1.5168),
        (-28.187, 1.93, None),
        (2980.825, 3.2, 1.51007),
        (-199.987, 2.32, None),
        (-160.139, 1.5, 1.84666),  # 20
        (30.484, 7.49, 1.497),
        (-55.247, 0.4, None),
        (51.991, 8.66, 1.497),
        (-33.408, 12.2, None),
        (0.0, 26.3, 1.51633),  # 25
        (0.0, d26, None),  # 26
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
print(json.dumps(out))
