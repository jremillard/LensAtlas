"""Lithography lens for 157.624 nm, 4 times smaller, NA 0.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 157.624  # nm
STOP = 37
EPD = 1.0  # no value depends on it
DISTANCE = 53.9318  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.0, -2.12961e-07, 1.09821e-11, 2.30928e-15, -6.53888e-19, -1.47169e-23, 1.17423e-26),
    5: (0.0, -1.20222e-07, -5.70833e-12, 1.54954e-15, -1.11092e-19, 1.0223e-24, 1.54127e-28),
    10: (0.0, 7.89247e-08, -1.10675e-10, -3.30039e-14, -5.0338e-18, 2.56453e-22, -3.54476e-26),
    12: (0.0, -2.6401e-07, 2.01084e-10, 4.46106e-14, 2.45816e-18, 2.04624e-21, -7.98657e-27),
    17: (0.0, -6.17875e-08, 1.27502e-11, 1.65143e-15, -1.96804e-19, 4.35607e-23, -3.91638e-27),
    26: (0.0, -6.09308e-08, -1.38511e-11, 1.09647e-15, -6.54943e-19, -5.76995e-23, -6.80525e-27),
    27: (-1638.4, -6.3554e-08, 1.02179e-11, 1.19695e-15, -1.88021e-18, 3.05419e-22, -2.3967e-26),
    30: (0.0, -1.74936e-08, 1.16777e-11, -2.8203e-15, 1.59537e-19, 4.95954e-23, -6.59274e-27),
    33: (0.0, -1.19387e-10, -7.67124e-13, -7.41363e-16, -3.87775e-21, 8.27365e-24, -1.01103e-27),
    40: (0.0, -8.13628e-09, 1.22451e-12, 1.25817e-16, 1.39682e-20, -5.34992e-25, 2.86241e-29),
    51: (0.0, 3.70718e-07, -2.46491e-11, -2.11213e-15, 7.18299e-19, -7.02161e-23, -2.59543e-26),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-100.35193, 12.278, 1.559238),  # 1
    (173.25952, 22.5188, None),
    (2957.10647, 37.5294, 1.559238),
    (-123.91124, 1.0, None),
    (401.76915, 30.9558, 1.559238),  # 5
    (-167.12701, 1.0, None),
    (160.14344, 32.5639, 1.559238),
    (-561.13914, 1.0, None),
    (130.84694, 27.5637, 1.559238),
    (64.14937, 19.7545, None),  # 10
    (1326.12657, 12.0588, 1.559238),
    (79.28038, 19.7487, None),
    (-179.38889, 12.0, 1.559238),
    (175.85617, 16.85, None),
    (-126.34477, 21.7662, 1.559238),  # 15
    (-430.76041, 1.0035, None),
    (-554.05872, 32.7681, 1.559238),
    (-125.92657, 1.1241, None),
    (2457.92518, 31.5823, 1.559238),
    (-220.14715, 1.0, None),  # 20
    (354.79802, 31.5155, 1.559238),
    (-282.33926, 1.0, None),
    (478.43567, 21.1371, 1.559238),
    (-578.52465, 1.0, None),
    (226.92835, 28.5955, 1.559238),  # 25
    (122.08258, 14.6058, None),
    (-2764.92201, 12.0, 1.6511),
    (92.56074, 27.8925, None),
    (-115.334, 18.9417, 1.6511),
    (294.27651, 2.2139, None),  # 30
    (373.26874, 29.2078, 1.559238),
    (-149.78065, 1.0, None),
    (219.84522, 39.6877, 1.559238),
    (-137.8913, 2.2987, None),
    (-145.40651, 20.0, 1.6511),  # 35
    (651.33144, 5.0, None),
    (0.0, 5.0, None),
    (297.13381, 44.9643, 1.559238),
    (-153.8817, 3.4389, None),
    (-137.51846, 12.2111, 1.6511),  # 40
    (-338.49514, 2.2552, None),
    (222.41705, 42.3168, 1.559238),
    (-199.0723, 1.6303, None),
    (-190.03065, 20.0, 1.6511),
    (360.9644, 1.1493, None),  # 45
    (200.37522, 39.5196, 1.559238),
    (-615.5872, 1.1984, None),
    (82.52054, 32.9835, 1.559238),
    (218.09275, 1.0366, None),
    (78.65925, 25.8579, 1.559238),  # 50
    (450.22903, 2.1898, None),
    (437.09594, 13.0, 1.6511),
    (87.7456, 1.9672, None),
    (99.48304, 17.7667, 1.559238),
    (146.38489, 12.0917, None),  # 55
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
out["magnification"] = magnification(lens)
out["bf"] = focus(lens)
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
