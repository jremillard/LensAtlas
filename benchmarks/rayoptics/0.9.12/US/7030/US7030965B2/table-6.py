"""Lithography lens for 157 nm with four mirrors, 5 times smaller, NA 0.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 157.6  # nm
STOP = 35
EPD = 1.0  # no value depends on it
DISTANCE = 60.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, 5.542e-09, -2.80967e-14, 7.78972e-19, -1.775e-23),
    15: (0.0, -1.09228e-08, -3.64285e-13, 1.42762e-17, -3.62739e-22),
    22: (0.0, 2.25626e-08, -1.54524e-13, 1.64766e-17, 1.64885e-21),
    30: (0.0, 3.79428e-08, 1.63017e-12, 6.84667e-17, -1.15849e-21),
    36: (0.0, -1.46106e-07, -5.02919e-12, -2.70461e-16, -1.86877e-20),
    39: (0.0, -1.59225e-07, 8.44367e-12, 1.20649e-16, -1.73041e-20),
    43: (0.0, 2.04302e-07, -4.22928e-12, 8.24463e-16, 7.19034e-21),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (419.18852, 19.580407, 1.56),  # 1
    (1680.57391, 254.993608, None),
    (-489.61861, -224.993608, "mirror"),
    (2084.90414, 254.993608, "mirror"),
    (-1514.77737, 69.985952, 1.56),  # 5
    (-244.82172, 1.0, None),
    (364.28042, 32.967769, 1.56),
    (-3138.44099, 509.623508, None),
    (-2184.60801, -442.83511, "mirror"),
    (149.68327, -20.0, 1.56),  # 10
    (559.08929, -16.788398, None),
    (263.00265, 16.788398, "mirror"),
    (559.08929, 20.0, 1.56),
    (149.68327, 472.83511, None),
    (1889.70924, 23.0, 1.56),  # 15
    (-264.21722, 1.0, None),
    (233.99661, 35.823627, 1.56),
    (-619.37646, 38.987456, None),
    (-5441.96593, 20.0, 1.56),
    (502.25155, 1.0, None),  # 20
    (182.75539, 20.0, 1.56),
    (97.20773, 1.457183, None),
    (97.56626, 26.063961, 1.56),
    (183.48181, 23.001316, None),
    (-240.13113, 20.0, 1.56),  # 25
    (145.02922, 19.973246, None),
    (-950.10258, 21.0, 1.56),
    (-183.48772, 69.067372, None),
    (126.47126, 23.315183, 1.56),
    (187.64534, 7.841194, None),  # 30
    (217.50174, 40.946892, 1.56),
    (-326.63509, 22.449513, None),
    (-196.62797, 20.0, 1.56),
    (-267.67602, 10.0, None),
    (0.0, 12.422431, None),  # 35
    (-340.0, 16.0, 1.56),
    (-248.5199, 1.0, None),
    (156.19975, 43.01845, 1.56),
    (-324.35639, 5.121067, None),
    (-177.96849, 15.0, 1.56),  # 40
    (-358.98302, 1.0, None),
    (107.39866, 29.810536, 1.56),
    (-5286.38967, 1.0, None),
    (88.60392, 20.0, 1.56),
    (178.21372, 1.0, None),  # 45
    (177.28766, 17.334341, 1.56),
    (131.47878, 1.213668, None),
    (131.32841, 15.001321, 1.56),
    (-1923.73296, 6.0, None),  # 49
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
