"""Lithography lens for 193 nm, NA 0.65, 4 times smaller, example 21. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 193.0  # nm
STOP = 25
EPD = 1.0  # no value depends on it
DISTANCE = 98.335  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.4160031, 2.884143e-08, 6.582259e-13, -7.423743e-17, 1.346767e-20, -1.692505e-24, 7.844268e-29),
    10: (-1.359457, 1.735654e-07, 1.154047e-12, -1.526172e-15, 1.015673e-18, -5.010171e-22, 4.485536e-26),
    11: (-0.2480087, 4.977349e-08, 3.201767e-12, 1.930247e-16, 1.184675e-18, -2.420938e-22, 2.859077e-26),
    17: (0.5040159, 8.56939e-10, 2.159964e-14, -1.113895e-17, -2.193301e-22, 7.842541e-27, -4.643321e-31),
    23: (0.1984249, -2.580296e-08, 5.027557e-12, 2.016255e-16, 3.503224e-20, -5.218697e-24, 2.670135e-28),
    27: (-0.02942081, 1.540566e-10, 6.050464e-13, -9.832385e-18, 5.668874e-21, -5.021468e-25, 2.055561e-29),
    30: (10.78454, -8.926844e-11, -1.049507e-14, -7.767053e-18, 3.904718e-22, -2.840378e-26, 6.58493e-31),
    38: (-0.1504836, -6.739257e-09, -8.785331e-12, -1.376541e-15, -6.840122e-19, 7.189611e-23, -2.842751e-26),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (287.464, 31.801, 1.5602),  # 1
    (-221.023, 1.981, None),
    (178.289, 23.482, 1.5602),
    (100.774, 16.799, None),
    (185.474, 28.268, 1.5602),  # 5
    (-248.716, 12.641, None),
    (-1830.438, 15.601, 1.5602),
    (118.144, 13.34, None),
    (-672.129, 12.203, 1.5602),
    (128.731, 22.26, None),  # 10
    (-128.312, 12.613, 1.5602),
    (260.849, 63.688, None),
    (1090.602, 36.65, 1.5014),
    (-263.371, 3.385, None),
    (1451.653, 34.659, 1.5014),  # 15
    (-321.128, 1.422, None),
    (500.707, 28.672, 1.5014),
    (-961.818, 1.0, None),
    (199.015, 57.083, 1.5014),
    (-507.319, 51.127, None),  # 20
    (-267.052, 14.311, 1.5602),
    (232.559, 30.137, None),
    (-158.226, 11.0, 1.5602),
    (221.812, 17.262, None),
    (0.0, 19.227, None),  # 25
    (-714.808, 23.0, 1.5014),
    (-191.62, 38.957, None),
    (2124.929, 40.223, 1.5014),
    (-254.391, 1.0, None),
    (2531.83, 22.743, 1.5014),  # 30
    (-476.179, 1.0, None),
    (141.233, 50.77, 1.5014),
    (550.246, 3.129, None),
    (117.089, 43.874, 1.5014),
    (271.65, 6.116, None),  # 35
    (392.644, 18.787, 1.5602),
    (83.993, 6.558, None),
    (86.609, 47.0, 1.5602),
    (316.957, 37.896, None),  # 39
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
