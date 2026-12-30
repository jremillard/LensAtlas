"""Lithography lens for 193 nm with two mirrors, 6 times smaller, NA 0.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 193.3  # nm
STOP = 15  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 49.9981  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, -1.55326e-09, -1.40791e-13, 1.76234e-18, -1.55625e-22, 0.0),
    7: (7.430564, 1.99e-09, -9.57889e-13, -1.22172e-16, 3.05937e-20, -1.26279e-23),
    10: (0.0, 4.34199e-10, 3.27908e-15, 3.60429e-20, -6.22589e-25, 0.0),
    13: (0.0, -6.01871e-08, -1.11865e-12, -1.77478e-17, 1.04425e-24, -2.36872e-26),
    17: (0.0, -1.27289e-08, 1.12712e-13, -2.3772e-19, 2.83035e-22, -1.77785e-26),
    24: (0.0, 1.98616e-08, -1.09623e-13, 1.06669e-17, -4.66071e-22, 8.53932e-27),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (521.54601, 23.0, 1.5603261),  # 1
    (-191794.5079, 0.944905, None),
    (194.28987, 30.0, 1.5603261),
    (452.66236, 300.0, None),
    (-589.38426, 12.0, 1.5603261),  # 5
    (1106.79674, 5.0, None),
    (-482.64964, -5.0, "mirror"),
    (1106.79671, -12.0, 1.5603261),
    (-589.38426, -273.707398, None),
    (455.39924, 477.535323, "mirror"),  # 10
    (300.69546, 29.0, 1.5603261),
    (-3836.44237, 191.527911, None),
    (-4996.75666, 15.0, 1.5603261),
    (1631.22452, 164.229823, None),
    (761.4397, 32.0, 1.5603261),  # 15
    (-416.24467, 7.787594, None),
    (385.9021, 43.19865, 1.5014548),
    (-325.55463, 16.575364, None),
    (-220.30976, 20.0, 1.5603261),
    (-755.61144, 9.063759, None),  # 20
    (359.10784, 37.871908, 1.5603261),
    (-1575.91947, 1.46456, None),
    (235.63612, 32.0, 1.5603261),
    (-2200.62013, 1.0, None),
    (159.8957, 33.6, 1.5603261),  # 25
    (2158.79385, 0.0, None),
    (406.09986, 9.5, 1.5603261),
    (68.76384, 4.196119, None),
    (70.58705, 75.473363, 1.5603261),
    (2340.17874, 8.0, None),  # 30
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
        glass = ["REFL"] if index == "mirror" else [index] if index else []
        sm.add_surface([radius, thickness, *glass])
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
