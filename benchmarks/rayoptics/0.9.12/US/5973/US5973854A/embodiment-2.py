"""Zoom lens, 15 elements, 22.5 to 215 mm, f/4.1 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d20, d28, d30
    1: (0.899, 21.762, 4.85, 5.0, 29.43856),
    2: (21.119, 9.674, 1.35, 16.149, 50.44252),
    3: (49.282, 0.7, 0.45, 19.987, 60.46103),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    6: (0.0, 7.3951e-06, -3.8618e-08, 8.0394e-10, -9.1685e-12, 6.7985e-14, -2.5355e-16, 3.7459e-19),
    25: (0.0, -7.0682e-06, -1.4312e-08, -8.4007e-09, -1.0069e-11, 8.4118e-13, 2.1686e-14, -2.7577e-16),
    26: (0.0, 6.581e-05, 2.9695e-07, -1.1289e-08, -3.2099e-11, 2.2579e-12, 1.7298e-14, -3.6261e-16),
}  # fmt: skip


def rows(d5, d13, d20, d28, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (111.532, 1.8, 1.834),  # 1
        (53.939, 6.3, 1.4931),
        (-459.002, 0.1, None),
        (49.474, 5.34, 1.4931),
        (389.658, d5, None),  # 5
        (81.484, 1.0, 1.6172),
        (15.452, 6.63, None),
        (-36.078, 1.0, 1.7545),
        (54.875, 0.1, None),
        (28.648, 3.51, 1.75),  # 10
        (-36.737, 1.12, None),
        (-21.151, 1.0, 1.7545),
        (184.647, d13, None),
        (0.0, 0.1, None),
        (21.71, 3.18, 1.48749),  # 15
        (-49.288, 0.1, None),
        (20.752, 3.24, 1.48749),
        (-103.029, 1.64, None),
        (-30.657, 1.0, 1.80741),
        (52.901, d20, None),  # 20
        (22.63, 3.66, 1.50378),
        (-32.955, 0.1, None),
        (-59.941, 2.41, 1.7985),
        (-29.499, 0.27, None),
        (-82.492, 1.0, 1.77551),  # 25
        (27.975, 0.1, None),
        (13.222, 1.0, 1.48749),
        (12.872, d28, None),
        (25.688, 1.51, 1.7545),
        (30.013, d30, None),  # 30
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
