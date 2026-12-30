"""Zoom lens, 9 elements, 6.59 to 44.66 mm, f/3.38 to 4.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.33  # no value depends on it

POSITIONS = {  # d4, d10, d16, d18
    1: (0.51, 15.31, 4.33, 4.79),
    2: (6.1, 7.69, 8.7, 5.9),
    3: (10.94, 0.96, 13.38, 2.97),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (0.0, 3.91299e-05, -2.37241e-08, -9.74933e-10, 9.42297e-12, 0.0),
    5: (0.0, 0.00028902, -3.84414e-06, 1.02143e-07, -1.03098e-09, 0.0),
    12: (0.0, -0.000785176, -1.27107e-05, -2.05e-06, 3.09824e-07, 0.0),
    13: (0.0, 0.000737881, 7.72037e-06, -2.42546e-06, 5.98491e-07, 0.0),
    17: (0.0, 0.000147559, 2.22902e-05, -1.71059e-06, 6.96801e-08, -1.13462e-09),
}  # fmt: skip


def rows(d4, d10, d16, d18):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (30.0, 0.8, 1.94595),  # 1
        (19.427, 0.15, None),
        (15.261, 3.25, 1.6935),
        (-46.728, d4, None),
        (-25.34, 0.9, 1.83481),  # 5
        (22.0, 1.42, None),
        (-15.101, 0.65, 1.883),
        (10.029, 0.43, None),
        (12.988, 1.83, 1.94595),
        (-444.889, d10, None),  # 10
        (0.0, 0.5, None),
        (4.675, 2.3, 1.58313),
        (-22.162, 0.15, None),
        (5.902, 1.25, 1.48749),
        (7.682, 0.5, 2.00069),  # 15
        (3.311, d16, None),
        (17.539, 2.7, 1.52542),
        (-18.997, d18, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.5, None),  # 20
        (0.0, 0.5, 1.51633),
        (0.0, 0.37, None),  # 22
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
