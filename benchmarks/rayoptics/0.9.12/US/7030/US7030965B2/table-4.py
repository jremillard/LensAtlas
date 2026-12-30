"""Lithography lens for 157 nm with four mirrors, 5 times smaller, NA 0.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 157.6  # nm
STOP = 33
EPD = 1.0  # no value depends on it
DISTANCE = 89.750712  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -8.15643e-08, 4.13258e-12, -1.13569e-16, 1.47898e-21),
    4: (0.0, 1.14732e-07, -2.19867e-12, 6.17602e-17, -3.22366e-22),
    14: (0.0, -1.17278e-07, 1.99688e-12, 6.88425e-17, -1.27291e-21),
    16: (0.0, 1.9146e-07, 1.72729e-12, -4.17938e-16, 1.22892e-20),
    24: (0.0, 1.01006e-07, -6.01731e-12, 3.36098e-16, -1.13255e-20),
    26: (0.0, -2.59409e-07, 2.00455e-11, -8.8651e-16, 2.03312e-20),
    28: (0.0, 2.5472e-07, -4.99612e-12, -1.01235e-16, 4.75827e-20),
    30: (0.0, -1.22986e-07, -2.97417e-11, -2.86999e-15, -3.14877e-19),
    32: (0.0, 2.60763e-07, 2.78223e-11, 3.11168e-15, 4.0914e-19),
    34: (0.0, -2.46966e-08, -3.288e-12, 1.55119e-15, 4.81917e-20),
    39: (0.0, 3.63517e-07, 6.88387e-13, 2.63082e-15, 4.01937e-19),
    41: (0.0, 1.71166e-07, -1.10988e-11, 9.89095e-16, 2.3804e-19),
    43: (0.0, 1.30469e-07, 1.32452e-10, -2.4654e-14, 4.04311e-18),
    44: (0.0, 7.36368e-07, 5.54124e-11, 1.11988e-14, 4.98595e-18),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (487.10912, 59.670314, 1.56),  # 1
    (-519.08376, 1.0, None),
    (903.03433, 15.0, 1.56),
    (1000.08801, 242.75325, None),
    (-175.15215, 13.359375, 1.56),  # 5
    (-345.12145, 4.339428, None),
    (-279.08379, -4.339428, "mirror"),
    (-345.12145, -13.359375, 1.56),
    (-175.15215, -153.071977, None),
    (1708.26507, 200.77078, "mirror"),  # 10
    (249.41241, 26.953146, 1.56),
    (718.70577, 1.0, None),
    (309.55923, 20.466222, 1.56),
    (307.16348, 1.0, None),
    (130.97653, 54.347087, 1.56),  # 15
    (-1198.98798, 237.403998, None),
    (-932.83768, -186.980264, "mirror"),
    (136.92807, -10.6875, 1.56),
    (362.11962, -9.736234, None),
    (239.02716, 9.736234, "mirror"),  # 20
    (362.11962, 10.6875, 1.56),
    (136.92807, 279.61657, None),
    (234.11735, 35.444231, 1.56),
    (166013.12617, 19.145884, None),
    (443.2934, 39.864137, 1.56),  # 25
    (5423.37926, 22.505878, None),
    (224.26889, 15.0, 1.56),
    (450.0, 191.487329, None),
    (131.47312, 15.0, 1.56),
    (73.42096, 6.655173, None),  # 30
    (107.95341, 21.906621, 1.56),
    (-557437.6955, 42.476569, None),
    (0.0, 2.832772, None),
    (-431.12055, 17.973889, 1.56),
    (-118.75437, 1.0, None),  # 35
    (99.31449, 15.0, 1.56),
    (127.78163, 1.0, None),
    (92.45252, 21.852801, 1.56),
    (118.80433, 6.195531, None),
    (198.80815, 21.182933, 1.56),  # 40
    (-156.29012, 1.0, None),
    (77.69761, 24.589309, 1.56),
    (443.022, 1.0, None),
    (133.51267, 31.188952, 1.56),
    (17904.27963, 6.018159, None),  # 45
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
