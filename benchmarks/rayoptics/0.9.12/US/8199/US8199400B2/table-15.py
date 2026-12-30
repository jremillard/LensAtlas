"""Immersion lithography system with 2 mirrors in line, 4:1, NA 1.3, tenth example. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 193.0  # nm
STOP = 41
EPD = 1.0  # no value depends on it
DISTANCE = 35.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    2: (0.0, 2.23e-08, 4.33e-12, -3.03e-16, 2.79e-20, -3.36e-24, 2.26e-28, -2.8e-33, -1.73e-37),
    12: (0.0, 1.88e-07, 2.77e-11, -4.05e-15, -2.39e-18, 1.4e-21, -3.87e-25, 5.49e-29, -3.09e-33),
    13: (0.0, -1.64e-07, -1.41e-12, -5.95e-15, -2.18e-18, 6.2e-22, -4.85e-26, 2.56e-29, -4.08e-33),
    19: (0.0, 1e-08, -4.07e-13, -1.03e-16, 2.01e-20, -6.52e-24, 1.34e-27, -1.27e-31, 5.46e-36),
    21: (-0.468594, 0.0, 1.68e-16, 2.66e-19, -2.52e-23, 1.91e-27, -8.03e-32, 1.83e-36, -1.72e-41),
    22: (-0.258782, 0.0, -2.25e-15, 4.56e-19, -7.45e-23, 7.82e-27, -4.5e-31, 1.44e-35, -1.76e-40),
    25: (0.0, 1.46e-07, -1.14e-11, 1.33e-15, -1.5e-19, 7.5e-24, 1.43e-28, -1.3e-31, 1.14e-35),
    27: (0.0, -1.45e-07, 1.44e-11, 1.58e-16, -1.6e-19, 6.2e-23, -1.02e-26, 1.65e-30, -1.59e-34),
    30: (0.0, 6.78e-08, 5.29e-12, 2.99e-17, -3.15e-20, 3.57e-24, -7.69e-28, 6.47e-32, -4.37e-37),
    31: (0.0, -4.22e-08, -1.13e-13, -2.12e-16, 3.7e-20, -8.27e-24, 1.28e-27, -1.13e-31, 4.59e-36),
    37: (0.0, -5.99e-08, 4.92e-13, 8.41e-17, 4.25e-21, -2.88e-25, 5.24e-31, 5.37e-35, 1.09e-39),
    40: (0.0, -1.37e-08, 1.2e-12, 1.32e-17, 5.28e-21, -5.23e-25, 2.93e-29, -9.06e-34, 2.79e-39),
    43: (0.0, -2.1e-08, 1.02e-12, -2.69e-18, 7.37e-21, -3.9e-25, -7.25e-30, 1.51e-33, -1.24e-38),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (220.440206, 90.193314, 1.5607857),  # 1
    (-2258.387326, 0.099978, None),
    (191.078269, 45.21979, 1.5607857),
    (-346.939277, 5.038291, None),
    (-862.704276, 11.999955, 1.5607857),  # 5
    (106.229194, 9.360323, None),
    (124.368852, 37.350319, 1.5607857),
    (2278.621151, 1.0, None),
    (130.547812, 11.999956, 1.5607857),
    (97.147988, 1.00002, None),  # 10
    (80.762223, 48.20009, 1.5607857),
    (-836.844333, 0.735286, None),
    (146.655061, 35.349711, 1.5607857),
    (-325.682663, 5.303246, None),
    (-237.715704, 10.0, 1.5607857),  # 15
    (97614.51754, 31.113387, None),
    (-55.878516, 25.725119, 1.5607857),
    (-84.463856, 3.412335, None),
    (-206.813589, 73.554079, 1.5607857),
    (-122.996844, 265.817443, None),  # 20
    (-188.846432, -225.817443, "mirror"),
    (170.512895, 266.104304, "mirror"),
    (617.040338, 25.358997, 1.5607857),
    (-340.978557, 1.0, None),
    (-575.873317, 11.999961, 1.5607857),  # 25
    (127.056764, 29.486792, None),
    (-919.909026, 11.999959, 1.5607857),
    (141.247218, 33.090673, None),
    (-327.789177, 14.007072, 1.5607857),
    (-187.527488, 1.002508, None),  # 30
    (1268.298268, 66.023641, 1.5607857),
    (-172.960759, 1.0, None),
    (-551.894279, 31.122194, 1.5607857),
    (-248.493705, 2.656579, None),
    (-5734.547222, 50.472484, 1.5607857),  # 35
    (-350.590281, 3.163294, None),
    (402.358109, 43.558538, 1.5607857),
    (-381.952357, 1.0, None),
    (-1074.912987, 18.425846, 1.5607857),
    (-432.576165, -8.977508, None),  # 40
    (0.0, 9.977508, None),
    (180.300844, 40.797225, 1.5607857),
    (6426.19364, 1.0, None),
    (84.482776, 36.262612, 1.5607857),
    (215.215262, 1.0, None),  # 45
    (53.879713, 33.812201, 1.5607857),
    (0.0, 3.0, 1.43667693),  # 47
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
