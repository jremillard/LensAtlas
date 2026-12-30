"""Immersion lithography system with 6 mirrors, 4:1, NA 1.2, fifth example. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 193.306  # nm
STOP = 37
EPD = 1.0  # no value depends on it
DISTANCE = 45.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, -2.87641e-08, -1.70437e-11, 2.46285e-15, -2.74317e-19, 2.07062e-23, -7.7953e-28),
    9: (0.0, 2.50612e-09, 2.9524e-14, 4.37607e-18, -5.55238e-22, 3.88749e-26, -1.13016e-30),
    10: (0.0, -6.92554e-09, 1.39659e-13, -1.09871e-18, 3.37519e-23, -1.45573e-27, 2.27951e-32),
    13: (0.0, 1.93713e-09, 1.07185e-12, -3.34552e-16, 3.54315e-20, -5.95219e-24, 3.41899e-28),
    18: (0.0, 1.37544e-07, -1.06394e-11, 7.70843e-17, 4.90298e-20, -3.23126e-24, 6.76814e-29),
    23: (0.0, 2.41559e-07, -1.03766e-11, -6.75114e-17, 1.11214e-19, -9.45408e-24, 3.57981e-28),
    26: (0.0, 2.6215e-08, -9.2548e-12, -1.77845e-16, 5.60675e-20, -2.81549e-24, 6.8945e-30),
    27: (0.0, -1.2643e-08, 1.64939e-13, -6.24373e-18, 2.07576e-22, -5.071e-27, 1.49848e-31),
    43: (0.0, 5.92282e-08, -1.5664e-12, 1.38582e-16, -4.07966e-21, 1.49819e-25, 1.10869e-30),
    45: (0.0, 2.42802e-07, 4.29662e-11, 1.6223e-15, 6.50272e-19, 3.23667e-22, -9.21777e-26),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 8.0, 1.5603261),  # 1
    (0.0, 9.4878, None),
    (-1694.255, 25.3802, 1.5603261),
    (-244.04741, 1.9583, None),
    (2654.01531, 49.2092, 1.5603261),  # 5
    (-159.85154, 1.1545, None),
    (294.54453, 34.3095, 1.5603261),
    (-572.08259, 156.2051, None),
    (-485.955875, -136.2051, "mirror"),
    (-1707.592, 412.6346, "mirror"),  # 10
    (-418.20026, -205.0204, "mirror"),
    (-604.0413, 160.2153, "mirror"),
    (-811.365609, -211.6245, "mirror"),
    (320.60531, 226.6245, "mirror"),
    (224.1326, 25.2194, 1.5603261),  # 15
    (346.75878, 1.0, None),
    (215.47954, 34.36, 1.5603261),
    (4953.192, 1.0, None),
    (266.87857, 19.9995, 1.5603261),
    (329.19442, 1.0, None),  # 20
    (196.4324, 20.0, 1.5603261),
    (115.8741, 6.4756, None),
    (170.000085, 39.3045, 1.5603261),
    (99.87482, 55.9109, None),
    (-412.64757, 24.7282, 1.5603261),  # 25
    (150.544595, 94.8545, None),
    (0.0, 57.3966, 1.5603261),
    (-227.16104, 1.0, None),
    (504.83819, 20.0, 1.5603261),
    (407.86902, 12.3535, None),  # 30
    (595.98854, 43.0398, 1.5603261),
    (-2001.40538, 1.0, None),
    (711.19871, 32.6046, 1.5603261),
    (8598.79354, 32.0466, None),
    (36209.93141, 30.0, 1.5603261),  # 35
    (-1731.78793, 1.0, None),
    (0.0, 12.6069, None),
    (503.84491, 53.3626, 1.5603261),
    (-1088.61181, 1.0, None),
    (192.53858, 61.7603, 1.5603261),  # 40
    (521.19424, 1.0, None),
    (122.792, 59.8433, 1.5603261),
    (289.246397, 1.0, None),
    (79.97315, 39.6326, 1.5014548),
    (96.330297, 1.0, None),  # 45
    (84.68828, 36.1715, 1.5014548),
    (0.0, 1.0, 1.43664),  # 47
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
out["bf"] = focus(lens)
out["magnification"] = magnification(lens)
print(json.dumps(out))
