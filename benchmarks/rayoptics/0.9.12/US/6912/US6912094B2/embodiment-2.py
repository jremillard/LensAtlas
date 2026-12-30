"""Lithography lens of quartz glass for 248 nm, NA 0.82. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 248.4  # nm
STOP = 31
EPD = 1.0  # no value depends on it
DISTANCE = 60.533  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.0, -9.38125e-08, 2.50879e-12, -6.27999e-17, 4.12928e-21, -2.17575e-25, 0.0),
    16: (0.0, 1.54761e-08, -2.39312e-13, 4.05575e-18, -7.34673e-23, 7.00382e-28, 0.0),
    24: (0.0, 4.46673e-08, -6.64292e-13, -2.78075e-17, 1.34132e-21, -1.0565e-26, -2.22069e-31),
    41: (0.0, -1.54863e-08, -2.55751e-14, 1.39035e-19, -1.53962e-22, -2.14246e-27, 8.42244e-32),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (456661.76, 14.007, 1.50839),  # 1
    (257.652, 35.928, None),
    (-111.976, 14.0, 1.50839),
    (-372.001, 15.312, None),
    (-177.016, 42.312, 1.50839),  # 5
    (-192.938, 1.0, None),
    (-1457.639, 36.216, 1.50839),
    (-267.611, 1.0, None),
    (1940.558, 37.76, 1.50839),
    (-430.648, 1.0, None),  # 10
    (688.317, 36.462, 1.50839),
    (-902.945, 1.0, None),
    (226.241, 47.929, 1.50839),
    (1191.278, 1.0, None),
    (248.626, 35.812, 1.50839),  # 15
    (1789.195, 50.884, None),
    (-4234.706, 18.811, 1.50839),
    (123.779, 31.361, None),
    (-463.315, 14.0, 1.50839),
    (210.723, 97.502, None),  # 20
    (-115.19, 17.865, 1.50839),
    (3048.133, 14.394, None),
    (-306.688, 55.025, 1.50839),
    (2288.537, 12.262, None),
    (-3110.668, 37.657, 1.50839),  # 25
    (-238.147, 1.0, None),
    (2784.239, 49.533, 1.50839),
    (-261.06, 1.0, None),
    (301.548, 50.456, 1.50839),
    (2090.868, 12.3, None),  # 30
    (0.0, 9.305, None),
    (9513.104, 55.412, 1.50839),
    (271.141, 27.421, None),
    (462.725, 50.112, 1.50839),
    (-564.778, 1.0, None),  # 35
    (-84302.567, 34.086, 1.50839),
    (-509.897, 1.0, None),
    (200.575, 46.481, 1.50839),
    (648.269, 1.007, None),
    (169.53, 35.871, 1.50839),  # 40
    (279.942, 8.224, None),
    (146.299, 54.467, 1.50839),
    (469.601, 7.273, None),
    (5116.633, 58.229, 1.50839),
    (1153.136, 10.25, None),  # 45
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
