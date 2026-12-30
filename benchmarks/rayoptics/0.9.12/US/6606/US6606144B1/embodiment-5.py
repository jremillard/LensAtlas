"""Lithography lens for 193 nm, 1:4, NA 0.75, with six aspheres. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 27
EPD = 1.0  # no value depends on it
DISTANCE = 55.000003  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.0, -9.69228e-08, 3.26972e-12, -9.44059e-17, 4.73154e-21, 7.28259e-25, -5.82964e-30),
    5: (0.0, -2.43951e-08, -1.20134e-12, -6.59871e-17, -3.99458e-21, -8.78285e-26, -2.31429e-29),
    16: (0.0, 2.933e-09, 1.97746e-12, 8.8571e-17, 3.356e-21, 7.61535e-25, 3.65525e-29),
    20: (0.0, 5.0609e-08, -9.2644e-12, 2.9234e-16, 2.02698e-20, -2.64577e-24, 1.25177e-28),
    29: (0.0, 1.4237e-08, 5.64687e-14, -2.38454e-18, -2.31787e-23, 2.48738e-28, -3.96109e-33),
    37: (0.0, 3.28323e-09, -1.04463e-12, -3.54474e-17, -1.25502e-21, -3.70501e-28, 1.57184e-30),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 15.0, 1.560326),  # 1
    (314.62704, 27.244624, None),
    (-123.18686, 27.378474, 1.560326),
    (-266.68374, 14.602794, None),
    (-150.0, 50.0, 1.560326),  # 5
    (-244.34192, 1.0, None),
    (-1198.84474, 44.914055, 1.560326),
    (-232.66356, 1.0, None),
    (5275.64252, 43.090859, 1.560326),
    (-360.63034, 5.030036, None),  # 10
    (285.72583, 47.577067, 1.560326),
    (4561.05389, 6.030041, None),
    (212.35017, 50.0, 1.560326),
    (796.03296, 35.691263, None),
    (762.23216, 50.0, 1.560326),  # 15
    (147.63565, 50.187741, None),
    (-185.70008, 15.0, 1.560326),
    (639.43295, 15.70172, None),
    (-153.51758, 15.0, 1.560326),
    (185.58159, 20.611177, None),  # 20
    (-255.87716, 50.0, 1.501455),
    (-249.68527, 3.980529, None),
    (-3778.76287, 35.0, 1.501455),
    (-224.75345, 129.599557, None),
    (280.0, 50.0, 1.560326),  # 25
    (-913.12886, 10.916703, None),
    (0.0, 33.865871, None),
    (-361.62622, 24.106015, 1.560326),
    (416.11728, 5.557131, None),
    (416.69495, 44.381334, 1.560326),  # 30
    (-543.90687, 1.0, None),
    (590.20673, 38.166548, 1.560326),
    (-590.20673, 24.232291, None),
    (180.0, 39.24385, 1.560326),
    (309.3834, 8.819688, None),  # 35
    (150.0, 50.0, 1.560326),
    (225.00345, 1.166306, None),
    (114.38119, 43.612328, 1.501455),
    (390.97069, 5.290357, None),
    (-7097.2808, 50.0, 1.501455),  # 40
    (0.0, 10.999994, None),  # 41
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
out["image"] = focus(lens)
print(json.dumps(out))
