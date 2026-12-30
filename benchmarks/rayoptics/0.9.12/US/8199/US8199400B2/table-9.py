"""Immersion lithography system with 2 mirrors in line, 4:1, NA 1.2, fourth example. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 193.0  # nm
STOP = 37
EPD = 1.0  # no value depends on it
DISTANCE = 35.0  # of the object
OBJECT_INDEX = 1.00030168

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    10: (0.0, 4.5e-07, -2.7e-11, 4.11e-14, -1.48e-17, 1.25e-20, -3.96e-24, 4.61e-28, 5.89e-32),
    17: (-0.609408, 0.0, 7.78e-15, 3.36e-19, -2.72e-23, 2.59e-27, -1.24e-31, 3.13e-36, -3.19e-41),
    18: (-0.404331, 0.0, -9.34e-15, -6.87e-19, 1.64e-25, 2.75e-27, -6.03e-31, 3.69e-35, -8.59e-40),
    22: (0.0, -6.14e-08, 3.42e-12, 2.9e-16, -4.54e-21, -1.65e-24, 1.25e-27, -1.97e-31, 1.57e-35),
    28: (0.0, 1.09e-07, 3.58e-12, 5.02e-16, -3.35e-20, -2.3e-24, 5e-29, -3.03e-32, 2.67e-36),
    29: (0.0, -2.77e-08, -7.08e-13, 5.74e-16, -4.78e-20, 3.19e-24, -2.07e-28, 6.57e-33, -8.15e-37),
    35: (0.0, -4.34e-08, 1.12e-13, 5.13e-17, -1.19e-21, -1.83e-26, 2.98e-31, 3.65e-35, -9.28e-40),
    39: (0.0, -1.96e-08, 2.57e-12, -8.29e-17, 5.74e-21, -6.59e-25, 5.81e-29, -2.82e-33, 5.86e-38),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (167.582589, 42.122596, 1.5607857),  # 1
    (-417.631156, 7.351797, None),
    (-242.658436, 14.999993, 1.5607857),
    (-639.381532, 1.0, 1.00029966),
    (118.161915, 52.272937, 1.5607857),  # 5
    (-405.15896, 2.506345, 1.00029966),
    (-349.632507, 57.987649, 1.5607857),
    (-625.61536, 0.999978, 1.00029966),
    (258.6518, 13.775087, 1.5607857),
    (3309.642007, 6.085525, 1.00029966),  # 10
    (2505.032734, 45.485164, 1.5607857),
    (-160.280782, 83.214895, 1.00029966),
    (-179.709766, 28.095749, 1.5607857),
    (-113.094268, 0.99999, 1.00029966),
    (-828.761389, 28.910199, 1.5607857),  # 15
    (-193.020806, 237.594315, 1.00029966),
    (-170.301754, -197.594315, "mirror"),
    (164.75935, 237.900412, "mirror"),
    (213.979631, 41.964013, 1.5607857),
    (-571.726494, 30.907497, 1.00029966),  # 20
    (-607.905756, 12.000001, 1.5607857),
    (213.467641, 20.540794, 1.00029966),
    (118232.9153, 10.073155, 1.5607857),
    (134.456642, 11.393332, 1.00029966),
    (193.022977, 12.19948, 1.5607857),  # 25
    (149.820622, 39.058556, 1.00029966),
    (-473.179277, 16.280318, 1.5607857),
    (-265.194438, 3.071697, 1.00029966),
    (-596.281929, 34.549024, 1.5607857),
    (-234.857742, 2.605623, 1.00029966),  # 30
    (-681.432168, 46.50367, 1.5607857),
    (-170.41214, 29.245335, 1.00029966),
    (709.34663, 59.972517, 1.5607857),
    (-519.598522, 1.519132, 1.00029966),
    (450.108474, 47.183961, 1.5607857),  # 35
    (-298.350498, -21.086597, 1.00029966),
    (0.0, 23.537621, 1.00029966),
    (195.285408, 43.215118, 1.5607857),
    (22862.90022, 1.012838, 1.00029966),
    (97.777305, 39.731996, 1.5607857),  # 40
    (292.58902, 4.247054, 1.00029966),
    (77.06685, 38.565556, 1.5607857),
    (0.0, 3.0, 1.43667693),  # 43
]


def build(table, distance=1e10, front=1.0):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    sm.gaps[0].medium = ConstantIndex(front, "front")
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
lens = build(ROWS, distance=DISTANCE, front=OBJECT_INDEX)
out["magnification"] = magnification(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
