"""Lithography lens of quartz glass for 248 nm, NA 0.82. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 248.4  # nm
STOP = 35
EPD = 1.0  # no value depends on it
DISTANCE = 53.785  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -1.22769e-07, 3.91902e-12, -1.54573e-16, 5.81458e-21),
    14: (0.0, 5.48518e-09, -3.71287e-14, -6.54689e-19, 1.54179e-23),
    22: (0.0, 2.48721e-08, -2.70011e-12, -1.40184e-16, -2.90417e-21),
    45: (0.0, 4.78408e-09, 2.28738e-14, -8.67747e-18, 1.63825e-22),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-1389.219, 25.0, 1.50839),  # 1
    (234.167, 38.998, None),
    (-102.435, 17.0, 1.50839),
    (1678.662, 8.983, None),
    (6096.345, 44.509, 1.50839),  # 5
    (-197.984, 1.003, None),
    (-1734.379, 34.196, 1.50839),
    (-305.392, 1.011, None),
    (845.43, 45.398, 1.50839),
    (-425.259, 2.389, None),  # 10
    (315.881, 35.123, 1.50839),
    (1240.127, 4.14, None),
    (377.898, 36.758, 1.50839),
    (-4217.598, 1.0, None),
    (239.656, 39.372, 1.50839),  # 15
    (1227.71, 38.926, None),
    (1415.772, 21.03, 1.50839),
    (199.038, 28.658, None),
    (-233.226, 16.799, 1.50839),
    (136.28, 29.897, None),  # 20
    (11572.716, 48.062, 1.50839),
    (4005.56, 19.859, None),
    (-147.265, 17.0, 1.50839),
    (288.349, 21.528, None),
    (-1136.286, 20.564, 1.50839),  # 25
    (460.382, 13.073, None),
    (13964.94, 34.001, 1.50839),
    (-238.368, 5.343, None),
    (7900.267, 35.691, 1.50839),
    (-303.283, 10.205, None),  # 30
    (281.108, 51.587, 1.50839),
    (-1499.268, 40.58, None),
    (-1199.144, 17.0, 1.50839),
    (249.77, 41.0, None),
    (0.0, 0.919, None),  # 35
    (495.786, 37.966, 1.50839),
    (-1137.747, 15.324, None),
    (-2097.155, 36.793, 1.50839),
    (-367.624, 1.0, None),
    (230.0, 40.103, 1.50839),  # 40
    (413.404, 1.0, None),
    (234.229, 41.871, 1.50839),
    (803.282, 3.792, None),
    (154.591, 45.408, 1.50839),
    (395.911, 7.175, None),  # 45
    (138.759, 47.541, 1.50839),
    (261.54, 10.75, None),
    (-2223.234, 49.636, 1.50839),
    (-1482.603, 11.251, None),  # 49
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
