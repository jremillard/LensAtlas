"""Lithography lens with a very wide field for 248 nm, NA 0.63. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 248.4  # nm
STOP = 29
EPD = 1.0  # no value depends on it
DISTANCE = 85.356  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    6: (0.0, -3.203e-08, -1.328e-12, -5.453e-17, 1.835e-21, -4.429e-25, 1.261e-29),
    20: (0.0, -7.24e-09, 1.661e-14, 2.382e-18, -6.976e-23, 6.623e-27, 0.0),
    24: (0.0, 4.238e-08, -2.311e-12, -2.642e-17, 4.774e-21, 0.0, 0.0),
    43: (0.0, 3.673e-08, 4.457e-13, 2.793e-17, -3.313e-21, 4.111e-25, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (336.044, 37.114, 1.50839),  # 1
    (-615.588, 1.0, None),
    (316.94, 33.74, 1.50839),
    (-989.58, 1.0, None),
    (359.629, 30.296, 1.50839),  # 5
    (159.197, 30.838, None),
    (-337.919, 15.0, 1.50839),
    (156.559, 49.488, None),
    (-124.689, 15.0, 1.50839),
    (1160.675, 36.007, None),  # 10
    (-2954.93, 51.128, 1.50839),
    (-209.121, 1.0, None),
    (2955.769, 55.617, 1.50839),
    (-271.245, 1.906, None),
    (274.463, 51.753, 1.50839),  # 15
    (0.0, 1.0, None),
    (324.91, 40.148, 1.50839),
    (0.0, 1.0, None),
    (195.148, 28.434, 1.50839),
    (274.486, 31.28, None),  # 20
    (-989.419, 15.0, 1.50839),
    (117.522, 43.78, None),
    (-183.081, 15.0, 1.50839),
    (257.814, 36.097, None),
    (-136.607, 33.693, 1.50839),  # 25
    (-3057.79, 3.802, None),
    (-1540.04, 47.077, 1.50839),
    (-207.905, 10.539, None),
    (0.0, 4.66, None),
    (2195.041, 42.729, 1.50839),  # 30
    (-290.604, 1.0, None),
    (488.043, 44.596, 1.50839),
    (-776.102, 26.234, None),
    (-290.901, 27.5, 1.50839),
    (-487.976, 1.919, None),  # 35
    (478.702, 42.713, 1.50839),
    (-1180.72, 4.283, None),
    (295.558, 41.897, 1.50839),
    (2379.702, 1.727, None),
    (191.779, 40.82, 1.50839),  # 40
    (501.27, 52.63, None),
    (271.114, 29.675, 1.50839),
    (966.299, 14.707, None),
    (-1253.62, 16.248, 1.50839),
    (87.496, 1.0, None),  # 45
    (70.339, 39.582, 1.50839),
    (616.178, 12.9803, None),  # 47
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
