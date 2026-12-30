"""Lithography lens of two fluoride crystals for 157 nm, 4 times smaller, NA 0.845. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 157.62  # nm
STOP = 33
EPD = 1.0  # no value depends on it
DISTANCE = 47.6439  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.0, -2.25213e-07, 8.54919e-12, -3.82324e-16, -3.15101e-20, 1.60874e-23, -1.69016e-27),
    5: (0.0, 2.68956e-08, -3.37112e-13, 1.78167e-17, -4.58342e-22, 3.21583e-25, 9.53761e-30),
    15: (0.0, -2.51687e-08, -1.08919e-12, -5.61817e-17, -2.72147e-21, -5.27629e-26, -8.03358e-30),
    19: (0.0, 3.89418e-08, 5.78717e-12, 2.26212e-18, 1.31053e-20, -2.44777e-24, 3.2475e-28),
    26: (0.0, 3.00381e-08, -1.0962e-13, -1.75786e-17, 5.50364e-22, -2.07928e-27, 1.60157e-31),
    29: (0.0, -2.43407e-08, 5.96396e-14, -8.33925e-18, 1.08673e-22, -7.9853e-27, 2.37943e-31),
    43: (0.0, -4.48251e-08, 2.92295e-12, -5.41906e-17, -6.50095e-21, 6.54955e-25, -2.00191e-29),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-2380.0509, 13.6278, 1.5593067),  # 1
    (171.7478261019, 26.7024, None),
    (-110.0, 13.1129, 1.5593067),
    (4921.0571, 11.7166, None),
    (-272.6690207092, 60.0, 1.5593067),  # 5
    (-180.1654, 1.0, None),
    (2763.881, 40.2373, 1.5593067),
    (-305.5742, 1.0, None),
    (365.9755, 50.0, 1.5593067),
    (-5893.0378, 10.0, None),  # 10
    (260.0, 36.2143, 1.5593067),
    (634.6682, 59.6148, None),
    (230.701, 37.337, 1.5593067),
    (962.5981, 1.0, None),
    (152.7062603458, 41.7394, 1.5593067),  # 15
    (1417.9856, 1.9957, None),
    (1636.2819, 40.4438, 1.65669),
    (104.2342, 34.363, None),
    (-169.9137178141, 13.0, 1.65669),
    (283.6735, 95.9901, None),  # 20
    (-115.5481, 42.0, 1.65669),
    (-5134.116, 1.0, None),
    (2326.7317, 50.0, 1.5593067),
    (-135.1195, 1.0, None),
    (-148.1207, 18.0, 1.65669),  # 25
    (1305.4319021448, 1.0, None),
    (486.165, 48.9796, 1.5593067),
    (-290.6419, 1.0, None),
    (-1918.5756494379, 25.8916, 1.5593067),
    (-340.4681, 4.205, None),  # 30
    (623.2663, 38.9621, 1.5593067),
    (-625.1668, 6.6653, None),
    (0.0, 37.7977, None),
    (632.195, 50.8672, 1.5593067),
    (-336.2637, 13.0123, None),  # 35
    (-240.4745, 28.0, 1.5593067),
    (-411.3026, 1.0, None),
    (2382.1181, 45.7518, 1.5593067),
    (-569.5006, 1.0, None),
    (491.6154, 30.235, 1.5593067),  # 40
    (0.0, 1.0, None),
    (141.6068, 40.8667, 1.5593067),
    (372.2287569048, 1.0, None),
    (204.714, 35.0066, 1.5593067),
    (736.2331, 3.992, None),  # 45
    (105724.5915, 49.2429, 1.5593067),
    (5041.4655, 9.5687, None),  # 47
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
