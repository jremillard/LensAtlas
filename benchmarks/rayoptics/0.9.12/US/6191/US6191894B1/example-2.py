"""Zoom lens, 11 elements, 4.5 to 45 mm, f/1.83 to 2.69. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.23  # no value depends on it

POSITIONS = {  # d5, d10, d13, d16, d24
    1: (0.39, 9.3, 1.53, 0.6, 1.117511),
    2: (7.63, 2.1, 0.46, 1.67, 1.038415),
    3: (9.3, 0.4, 1.42, 0.71, 1.049692),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (0.0, -0.000749387, 0.000112513, -1.32095e-05, 4.67631e-07),
    13: (0.0, 0.000312888, 9.40397e-05, -1.34729e-05, 5.48287e-07),
    16: (0.0, 0.00361762, -0.000372745, 6.41189e-05, -5.78093e-06),
    22: (0.0, -0.0019749, 0.000330992, -5.38584e-05, 3.11231e-06),
}  # fmt: skip


def rows(d5, d10, d13, d16, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (22.072, 0.5, 1.92286),  # 1
        (13.468, 4.34, 1.6779),
        (-77.514, 0.1, None),
        (11.061, 2.2, 1.56384),
        (20.097, d5, None),  # 5
        (24.184, 0.5, 1.8061),
        (4.829, 1.2, None),
        (-6.403, 0.5, 1.883),
        (3.781, 1.27, 1.92286),
        (29.963, d10, None),  # 10
        (0.0, 0.1, None),
        (6.008, 2.02, 1.58913),
        (-32.795, d13, None),
        (4.058, 0.5, 1.84666),
        (2.637, 2.2, 1.58313),  # 15
        (-12.367, d16, None),
        (39.15, 0.5, 1.883),
        (2.791, 1.47, None),
        (0.0, 1.6, 1.5168),
        (0.0, 0.94, None),  # 20
        (8.664, 1.74, 1.60578),
        (-8.313, 0.1, None),
        (0.0, 2.25, 1.5168),
        (0.0, d24, None),  # 24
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
