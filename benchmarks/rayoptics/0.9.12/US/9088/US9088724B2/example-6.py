"""Zoom lens, 11 elements, 4.56 to 113.66 mm, f/2.67 to 7.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.23  # no value depends on it

POSITIONS = {  # d5, d11, d19, d21, d23
    1: (0.27, 22.18, 2.12, 2.12, 6.46),
    2: (11.78, 7.83, 10.42, 4.86, 4.21),
    3: (21.3, 0.1, 12.61, 12.57, 0.9),
}

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.0, -2.08123e-05, -3.05414e-08, 0.0),
    5: (0.0, -2.31823e-06, 8.57958e-08, 0.0),
    8: (0.0, 9.29998e-05, 1.48758e-06, 0.0),
    13: (0.0, -0.000195212, -3.30607e-06, 6.34341e-08),
    14: (0.0, 0.000124066, -2.21634e-06, 1.70957e-07),
    22: (0.0, -0.000438005, 1.28908e-05, 0.0),
    23: (0.0, 0.000162365, 1.53461e-05, 0.0),
}  # fmt: skip


def rows(d5, d11, d19, d21, d23):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.0, None),  # 1
        (23.15, 0.8, 1.8081),
        (17.932, 0.1, None),
        (14.372, 4.1, 1.497),
        (-139.631, d5, None),  # 5
        (-1627.983, 0.39, 1.883),
        (6.623, 3.03, None),
        (-15.325, 0.4, 1.7432),
        (18.414, 0.09, None),
        (15.353, 1.9, 1.94595),  # 10
        (-91.081, d11, None),
        (0.0, 1.0, None),
        (6.731, 2.3, 1.59201),
        (-26.537, 0.1, None),
        (7.961, 1.94, 1.57135),  # 15
        (-14.641, 0.3, 1.91082),
        (5.518, 0.53, None),
        (12.864, 1.4, 1.5311),
        (-20.728, d19, None),
        (-12.751, 0.35, 1.5311),  # 20
        (25.974, d21, None),
        (-422.12, 2.31, 1.5311),
        (-7.273, d23, None),
        (0.0, 0.3, 1.51633),
        (0.0, 0.4, None),  # 25
        (0.0, 0.5, 1.51633),
        (0.0, 0.53, None),  # 27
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
