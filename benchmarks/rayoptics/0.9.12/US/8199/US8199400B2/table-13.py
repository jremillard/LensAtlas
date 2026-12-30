"""Immersion lithography system with 2 mirrors in line, 4:1, NA 1.3, eighth example. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 193.0  # nm
STOP = 45
EPD = 1.0  # no value depends on it
DISTANCE = 35.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    2: (0.0, 5.14e-08, -3.8e-14, -1.94e-18, 4.21e-21, -7.98e-25, 6.31e-29, -2.12e-34, -1.42e-37),
    12: (0.0, 2.47e-07, 3.12e-11, -4.32e-15, 1.9e-18, -1.98e-22, 2.16e-26, -3.06e-31, 4.4e-34),
    13: (0.0, 6.72e-08, 2.44e-11, 1.29e-15, 3.61e-19, 5.61e-22, -4.89e-26, 1.03e-30, 5.75e-34),
    21: (0.0, -1.49e-08, 5.94e-13, -3.47e-17, -4.54e-22, -1.73e-25, 3.64e-29, -2.29e-33, 1.51e-37),
    23: (-0.4498, 0.0, -6.07e-16, -1.49e-19, 7.27e-24, -4.02e-28, 9.03e-33, -7.65e-38, -5.25e-43),
    24: (-0.304978, 0.0, -4.92e-15, 4.31e-20, -3.35e-23, 2.63e-27, -1.39e-31, 3.83e-36, -4.49e-41),
    30: (0.0, -2.2e-07, -1.47e-11, -6.27e-17, -7.88e-20, 3.08e-23, -5.95e-27, 6.01e-31, -2.86e-35),
    34: (0.0, 1.5e-07, 1.13e-11, 5.33e-16, 5.07e-21, -4.57e-24, -2.28e-28, -1.86e-32, 1.72e-35),
    35: (0.0, -9.41e-08, -6.32e-13, -4.1e-17, -1.21e-20, -2.81e-24, 8.14e-29, 5.3e-33, -2.48e-36),
    41: (0.0, -6.08e-08, -6.68e-14, 9.32e-17, 1.98e-21, -8.05e-26, 9.24e-32, -1.69e-34, 6.17e-39),
    44: (0.0, -7.09e-09, 4.04e-13, 2.36e-17, 5.85e-22, -5.55e-26, 6.24e-30, -3.15e-34, 5.34e-39),
    47: (0.0, -6.42e-08, 4.46e-12, -2.33e-16, 1.6e-20, -7.22e-25, 1.37e-29, 3.59e-34, -9.82e-39),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (186.586828, 23.414502, 1.5607857),  # 1
    (597.259215, 10.26813, None),
    (246.448938, 35.48684, 1.5607857),
    (-495.470793, 0.999999, None),
    (174.29392, 12.0, 1.5607857),  # 5
    (105.886625, 42.974925, None),
    (298.014263, 30.569503, 1.5607857),
    (-362.490174, 0.999996, None),
    (197.585289, 26.9647, 1.5607857),
    (115.191376, 6.433657, None),  # 10
    (87.197031, 33.092701, 1.5607857),
    (-21177.81881, 11.342683, None),
    (170.163316, 22.577563, 1.5607857),
    (-397.634502, 6.245625, None),
    (-329.557796, 25.65494, 1.5607857),  # 15
    (-440.379282, 27.044628, None),
    (-57.443645, 14.999995, 1.5607857),
    (-75.393191, 18.813359, None),
    (-65.427115, 14.999993, 1.5607857),
    (-85.530419, 0.099998, None),  # 20
    (-227.629071, 32.632252, 1.5607857),
    (-113.134147, 273.116577, None),
    (-185.855248, -233.116577, "mirror"),
    (187.338489, 273.423654, "mirror"),
    (277.370431, 23.120389, 1.5607857),  # 25
    (1042.417218, 0.999997, None),
    (232.607011, 22.047511, 1.5607857),
    (681.476699, 7.231337, None),
    (-4285.293249, 15.0, 1.5607857),
    (110.856061, 30.36008, None),  # 30
    (-2955.113107, 12.0, 1.5607857),
    (119.488431, 40.054646, None),
    (-194.926507, 10.0, 1.5607857),
    (-199.009301, 0.999987, None),
    (7009.414576, 51.207677, 1.5607857),  # 35
    (-165.020018, 1.0, None),
    (-367.692901, 34.170188, 1.5607857),
    (-197.86104, 1.0, None),
    (-660.167042, 61.861902, 1.5607857),
    (-205.342177, 1.0, None),  # 40
    (465.895739, 25.776885, 1.5607857),
    (-2628.836635, 0.099011, None),
    (8527.260833, 40.948445, 1.5607857),
    (-271.386413, 0.0, None),
    (0.0, 0.0, None),  # 45
    (243.774903, 41.095341, 1.5607857),
    (-3313.940195, 1.0, None),
    (83.350349, 42.069771, 1.5607857),
    (208.118275, 1.0, None),
    (55.435689, 36.911372, 1.5607857),  # 50
    (0.0, 3.0, 1.43667693),  # 51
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
out["magnification"] = magnification(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
