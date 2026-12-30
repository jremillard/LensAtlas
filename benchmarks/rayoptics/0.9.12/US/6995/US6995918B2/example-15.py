"""Lithography lens with four mirrors on one axis for 157 nm, 4 times smaller, NA 0.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 157.0  # nm
STOP = 15
EPD = 1.0  # no value depends on it
DISTANCE = 50.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 7.845851e-08, 3.480979e-12, -2.192632e-16, 2.652275e-20, -1.461145e-23, 1.281999e-27),
    2: (0.0, 1.287363e-07, 5.2131e-12, -3.909292e-16, -2.757054e-20, 0.0, 0.0),
    3: (0.0, 5.511695e-08, 2.742398e-12, 2.976607e-16, -8.135784e-20, 3.995845e-23, -2.211509e-27),
    5: (0.9757356, 2.245223e-08, 4.96165e-13, 4.876359e-17, -9.218124e-21, 3.224225e-24, -1.287665e-28),
    7: (0.0, 5.511695e-08, 2.742398e-12, 2.976607e-16, -8.135784e-20, 3.995845e-23, -2.211509e-27),
    8: (-0.2324211, -3.741519e-09, -2.965745e-14, 3.165593e-19, -1.721869e-22, 1.248827e-26, -4.508298e-32),
    9: (-0.135156, -4.438792e-12, 4.120307e-18, 6.561688e-23, 1.639361e-26, -3.247603e-31, 1.929812e-36),
    10: (0.0, 1.134555e-08, -5.474633e-13, -1.044929e-16, 1.349222e-20, -5.294016e-25, -6.522725e-30),
    12: (2.922694, 2.32594e-08, -2.396438e-13, -1.043028e-16, 2.382476e-20, -1.683354e-24, 3.41309e-29),
    14: (0.0, 1.134555e-08, -5.474633e-13, -1.044929e-16, 1.349222e-20, -5.294016e-25, -6.522725e-30),
    16: (0.0, -5.99435e-08, -4.756412e-12, -8.685536e-17, -1.026534e-19, 2.849939e-23, -2.173374e-27),
    18: (0.0, -8.29083e-08, -4.98487e-12, 1.936271e-15, 8.131779e-21, -3.631059e-23, 2.226964e-27),
    20: (0.0, 4.860989e-08, 1.213638e-11, -2.550341e-15, 9.673512e-20, -3.275165e-23, 5.637523e-27),
    23: (0.0, -4.300839e-07, -3.408055e-11, -3.710689e-15, -2.158579e-18, -3.457497e-21, 4.90909e-25),
    24: (0.0, -3.101203e-07, -4.766363e-11, 1.545142e-15, 1.795645e-20, -1.908395e-21, 8.087019e-25),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (204.213, 15.833, 1.56),  # 1
    (3825.784, 413.292, None),
    (-106.572, 15.0, 1.56),
    (-857.552, 17.304, None),
    (-187.562, -17.304, "mirror"),  # 5
    (-857.552, -15.0, 1.56),
    (-106.572, -408.626, None),
    (-1909.161, 951.629, "mirror"),
    (-858.848, -459.71, "mirror"),
    (-214.544, -26.074, 1.56),  # 10
    (-423.622, -4.701, None),
    (-291.919, 4.701, "mirror"),
    (-423.622, 26.074, 1.56),
    (-214.544, 400.01, None),
    (0.0, 59.759, None),  # 15
    (424.663, 15.005, 1.56),
    (-637.707, 0.101, None),
    (135.307, 20.95, 1.56),
    (482.071, 0.101, None),
    (86.18, 31.425, 1.56),  # 20
    (180.516, 9.606, None),
    (108.812, 15.0, 1.56),
    (55.211, 16.293, None),
    (82.713, 23.334, 1.56),
    (-343.416, 36.0, None),  # 25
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
