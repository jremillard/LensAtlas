"""Lithography lens with a very wide field for 248 nm, NA 0.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 248.4  # nm
STOP = 29
EPD = 1.0  # no value depends on it
DISTANCE = 85.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, -2.583e-08, -1.4132e-12, -7.1032e-17, 9.7808e-22, -3.4814e-25),
    10: (0.0, -5.2948e-09, 1.6031e-12, -4.113e-17, -5.8947e-22, 3.0968e-26),
    22: (0.0, 3.2206e-08, 1.8939e-12, 9.9966e-17, 2.8187e-21, 4.7609e-25),
    24: (0.0, 3.8141e-08, -3.4162e-12, 1.2024e-19, 9.969e-21, -2.2108e-25),
    27: (0.0, 1.2927e-09, 1.7523e-13, 3.6435e-18, 1.1104e-22, 1.033e-26),
    43: (0.0, 2.3875e-08, 1.3965e-12, -4.3074e-17, 3.1012e-21, -1.9832e-26),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (370.169, 36.976, 1.50839),  # 1
    (-539.027, 1.0, None),
    (260.614, 35.323, 1.50839),
    (-1805.66, 1.0, None),
    (237.342, 21.572, 1.50839),  # 5
    (139.323, 31.377, None),
    (-516.888, 17.0, 1.50839),
    (150.0, 42.425, None),
    (-147.29, 15.0, 1.50839),
    (816.066, 35.905, None),  # 10
    (-147.082, 27.0, 1.50839),
    (-225.4, 1.0, None),
    (-41392.0, 53.976, 1.50839),
    (-227.618, 1.0, None),
    (-8608.53, 50.952, 1.50839),  # 15
    (-284.185, 1.0, None),
    (243.06, 59.2, 1.50839),
    (-37613.5, 1.0, None),
    (203.88, 49.991, 1.50839),
    (1553.442, 32.55, None),  # 20
    (-1036.81, 17.0, 1.50839),
    (148.605, 42.594, None),
    (-191.614, 15.0, 1.50839),
    (189.595, 41.625, None),
    (-146.676, 18.454, 1.50839),  # 25
    (-1600.72, 18.651, None),
    (-759.531, 35.576, 1.50839),
    (-211.058, 10.001, None),
    (0.0, 7.194, None),
    (2974.88, 48.903, 1.50839),  # 30
    (-260.354, 1.0, None),
    (533.226, 51.054, 1.50839),
    (-497.281, 16.334, None),
    (-297.478, 28.0, 1.50839),
    (-410.191, 6.962, None),  # 35
    (432.489, 35.698, 1.50839),
    (5542.48, 1.0, None),
    (339.32, 38.398, 1.50839),
    (2529.767, 1.073, None),
    (205.053, 40.997, 1.50839),  # 40
    (570.26, 44.016, None),
    (526.794, 28.369, 1.50839),
    (999.637, 7.316, None),
    (363.9, 26.929, 1.50839),
    (80.011, 6.368, None),  # 45
    (68.127, 47.548, 1.50839),
    (333.792, 13.6933, None),  # 47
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
