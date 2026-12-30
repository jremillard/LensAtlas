"""Zoom lens, 8 elements, 4.7 to 22.33 mm, f/2.86 to 6.82. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.24  # no value depends on it

POSITIONS = {  # d6, d12, d14
    1: (18.933, 5.647, 2.453),
    2: (6.118, 11.325, 2.453),
    3: (0.551, 23.49, 1.9),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, 0.000430375, -4.944706e-05, 9.962142e-07, -3.465797e-09),
    4: (-1.0, 0.0004389406, -5.357607e-05, 5.107936e-07, 5.970346e-09),
    5: (-1.0, -0.0002614729, 1.658909e-05, -8.600491e-07, 3.502732e-09),
    6: (-1.0, -0.0005409022, 1.334616e-05, -3.429275e-07, -5.836463e-09),
    11: (-1.0, 0.001958219, -0.0002418694, 3.964571e-05, -4.643568e-06),
    12: (-1.0, 0.005356781, -6.6212e-05, 4.656756e-05, -4.737555e-06),
    13: (-1.0, 0.0004594606, -2.805425e-05, 8.392772e-07, 0.0),
    14: (-1.0, 0.001056299, -7.175277e-05, 2.487669e-06, -2.450463e-08),
}  # fmt: skip


def rows(d6, d12, d14):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (210.653, 0.6, 1.603),  # 1
        (6.395, 2.06, None),
        (10.802, 0.92, 1.544),
        (7.525, 0.66, None),
        (8.876, 1.59, 1.634),  # 5
        (16.726, d6, None),
        (5.298, 1.61, 1.804),
        (-9.628, 0.005, 1.514),
        (-9.628, 0.8, 1.699),
        (18.153, 0.52, None),  # 10
        (57.367, 0.87, 1.634),
        (9.298, d12, None),
        (36.239, 1.85, 1.544),
        (-15.888, d14, None),
        (0.0, 0.3, 1.517),  # 15
        (0.0, 0.3, None),
        (0.0, 0.5, 1.517),
        (0.0, 0.4, None),  # 18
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
