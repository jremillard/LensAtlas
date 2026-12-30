"""Lithography lens with four mirrors on one axis for 157 nm, NA 0.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 157.63  # nm
STOP = 37
EPD = 1.0  # no value depends on it
DISTANCE = 34.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 2.733e-08, 2.0113e-12, -8.7126e-17, 1.181e-20),
    11: (0.0, 4.7481e-09, 5.0657e-13, -2.8459e-18, 9.3483e-22),
    18: (0.0, -1.0796e-08, 1.7083e-14, -3.2818e-17, 1.4363e-21),
    26: (0.0, -4.1994e-09, -9.0403e-14, -2.974e-18, -1.0634e-22),
    28: (0.0, 1.5558e-08, -8.5409e-13, 1.2324e-17, -5.597e-22),
    34: (0.0, -1.6477e-08, 1.5551e-12, -5.4207e-17, 5.5674e-21),
    40: (0.0, 6.2852e-08, -9.1553e-12, -6.2804e-16, -9.4662e-20),
    45: (0.0, -1.1359e-07, 2.8152e-10, -1.7188e-13, 5.0774e-17),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (147.23281, 21.0, 1.55841),  # 1
    (236.79522, 1.0, None),
    (145.44401, 27.0, 1.55841),
    (224.64885, 51.185724, None),
    (-223.00016, 25.004072, 1.55841),  # 5
    (-184.59445, 162.666291, None),
    (-97.2363, 12.0, 1.55841),
    (-928.69926, 24.980383, None),
    (-75.28503, 15.0, 1.55841),
    (-116.14787, 3.0, None),  # 10
    (-134.28262, -3.0, "mirror"),
    (-116.14787, -15.0, 1.55841),
    (-75.28503, -24.980383, None),
    (-928.69926, -12.0, 1.55841),
    (-97.2363, -162.666291, None),  # 15
    (-184.59445, -25.004072, 1.55841),
    (-223.00016, -11.195502, None),
    (-363.91714, 11.195502, "mirror"),
    (-223.00016, 25.004072, 1.55841),
    (-184.59445, 162.666291, None),  # 20
    (0.0, 15.0, None),
    (0.0, 24.980383, None),
    (0.0, 67.808099, None),
    (0.0, 266.861281, None),
    (-470.62323, -266.861281, "mirror"),  # 25
    (-210.8457, 266.861281, "mirror"),
    (0.0, 35.031723, None),
    (1621.8, 33.0, 1.55841),
    (-747.60113, 67.85932, None),
    (827.21786, 27.0, 1.55841),  # 30
    (-1939.5, 20.227637, None),
    (197.25357, 14.999969, 1.55841),
    (128.31113, 39.542169, None),
    (-1370.1, 24.0, 1.55841),
    (-253.41246, 18.476467, None),  # 35
    (109.90063, 30.001392, 1.55841),
    (242.2374, 22.529315, None),
    (-264.99438, 46.219742, 1.55841),
    (-372.29467, 0.998929, None),
    (173.30822, 24.0, 1.55841),  # 40
    (1411.6, 4.8459, None),
    (110.28842, 22.740804, 1.55841),
    (160.79657, 13.371732, None),
    (69.10873, 45.1856, 1.55841),
    (-895.78799, 11.999039, None),  # 45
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
