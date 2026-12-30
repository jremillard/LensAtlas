"""Lithography lens with a beam splitter and a concave mirror for 157 nm, NA 0.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 157.63  # nm
STOP = 30
EPD = 1.0  # no value depends on it
DISTANCE = 23.873  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    5: (0.0, -1.91e-09, -1.44e-13, -2e-18, -1.6e-22, 0.0, 0.0, 0.0, 0.0),
    16: (0.0, 3.41e-09, -4.59e-14, -1.75e-18, -2.93e-23, 0.0, 0.0, 0.0, 0.0),
    19: (0.0, 7.84e-08, -6.81e-14, -5.41e-17, -5.23e-21, 1.14e-25, 0.0, 0.0, 0.0),
    22: (0.0, 2.18e-08, -6.21e-13, -3.93e-17, -5.46e-21, 3.07e-25, 0.0, 0.0, 0.0),
    26: (0.0, -2.75e-10, -7.95e-15, -1.39e-19, -3.14e-24, -7.02e-29, 0.0, 0.0, 0.0),
    31: (0.0, 4.74e-08, 1.46e-12, 7.89e-19, 2.73e-20, -7.42e-24, 1.41e-27, -1.4e-31, 6.38e-36),
    40: (0.0, 8.08e-08, -1.64e-12, 2.18e-16, -3.23e-21, 9.02e-24, 0.0, 0.0, 0.0),
    44: (0.0, -1.84e-07, 2.16e-10, -2.04e-13, 8.2e-17, 1.26e-23, -1.07e-34, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-514.1255, 15.011, 1.55841),  # 1
    (874.9597, 19.658, None),
    (-164.7782, 17.592, 1.55841),
    (591.5312, 16.698, None),
    (-411.5495, 39.945, 1.55841),  # 5
    (-253.8743, 0.805, None),
    (44050.2337, 28.964, 1.55841),
    (-488.2655, 0.819, None),
    (6892.6647, 30.767, 1.55841),
    (-416.1366, 1.7, None),  # 10
    (-2639.6629, 36.25, 1.55841),
    (-314.0, 125.023, None),
    (0.0, -125.023, "mirror"),
    (656.3795, -20.364, 1.55841),
    (387.2599, -5.088, None),  # 15
    (-221.0043, -38.961, 1.55841),
    (-594.7813, -104.385, None),
    (2025.3852, -15.114, 1.55841),
    (-130.7295, -32.824, None),
    (450.0559, -15.487, 1.55841),  # 20
    (-237.9966, -2.286, None),
    (-233.843, -15.026, 1.55841),
    (-387.8199, -11.6, None),
    (0.0, -260.009, 1.55841),
    (0.0, -21.118, None),  # 25
    (465.2956, 21.118, "mirror"),
    (0.0, 130.0, 1.55841),
    (0.0, -130.0, "mirror"),
    (0.0, -2.5, None),
    (0.0, -2.955, None),  # 30
    (-1477.4814, -20.003, 1.55841),
    (515.0828, -4.354, None),
    (403.7271, -20.0, 1.55841),
    (863.568, -0.7, None),
    (-115.1616, -26.976, 1.55841),  # 35
    (-99.4329, -20.828, None),
    (-208.5305, -27.07, 1.55841),
    (288.8063, -0.7, None),
    (-111.6732, -20.0, 1.55841),
    (-290.3444, -0.7, None),  # 40
    (-115.7493, -42.235, 1.55841),
    (1800.1763, -0.7, None),
    (-1543.2041, -20.0, 1.55841),
    (-1520.1184, -4.126, None),  # 44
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
