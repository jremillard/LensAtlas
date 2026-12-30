"""Lithography lens for 193 nm, NA 0.65, 4 times smaller, example 9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 193.0  # nm
STOP = 20
EPD = 1.0  # no value depends on it
DISTANCE = 98.214  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, 3.765611e-08, 3.857832e-13, 2.140099e-17, -7.657e-22, 4.433241e-25, -4.391693e-29),
    8: (0.0, 1.066079e-07, 5.208923e-12, 1.839063e-16, 1.530801e-19, 9.302962e-24, -5.916181e-27),
    12: (0.0, 3.799718e-09, 2.913747e-14, -1.192573e-18, 3.79018e-22, -3.152611e-26, 1.892071e-30),
    18: (0.0, -2.09322e-08, -3.107989e-12, -1.945659e-16, -1.455401e-20, 1.127026e-24, -1.445302e-28),
    22: (0.0, 1.011214e-08, 2.021265e-13, 9.016095e-18, 2.046099e-22, 3.329047e-27, 3.174893e-31),
    25: (0.0, -5.788514e-09, -3.819654e-13, 8.070465e-19, -3.300433e-22, 7.913976e-27, -5.366459e-31),
    31: (0.0, -5.149679e-08, -5.336959e-12, 4.625129e-16, -1.392531e-20, 4.069475e-24, -4.957972e-28),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 15.704, 1.5602),  # 1
    (-299.434, 1.0, None),
    (175.0, 23.792, 1.5602),
    (0.0, 9.571, None),
    (145.117, 32.038, 1.5602),  # 5
    (100.0, 17.662, None),
    (0.0, 11.0, 1.5602),
    (123.021, 20.788, None),
    (-161.438, 11.0, 1.5602),
    (154.557, 86.015, None),  # 10
    (0.0, 35.66, 1.5602),
    (-212.876, 1.0, None),
    (766.932, 44.175, 1.5602),
    (-268.029, 1.0, None),
    (226.018, 41.814, 1.5602),  # 15
    (-1378.93, 63.794, None),
    (0.0, 11.0, 1.5602),
    (167.725, 28.903, None),
    (-181.282, 11.0, 1.5602),
    (151.497, 109.955, None),  # 20
    (0.0, 26.211, 1.5602),
    (-281.746, 1.0, None),
    (270.807, 44.763, 1.5602),
    (-760.019, 61.715, None),
    (272.524, 29.142, 1.5602),  # 25
    (0.0, 1.0, None),
    (160.854, 31.901, 1.5602),
    (490.918, 1.0, None),
    (150.0, 47.0, 1.5602),
    (139.001, 12.403, None),  # 30
    (464.315, 23.386, 1.5602),
    (0.0, 45.394, None),  # 32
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = abs(magnification(lens))
out["image"] = focus(lens)
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
