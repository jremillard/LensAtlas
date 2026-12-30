"""US6008884A, example 8: lens for printing chips with ultraviolet light, NA 0.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 248.4  # nm
STOP = 41
EPD = 1.0  # no value depends on it
DISTANCE = 92.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    14: (0.0, -8.25926e-08, -2.20422e-12, -4.47231e-17, -1.46561e-20, 1.84702e-24, -2.87752e-28),
    34: (0.0, -5.02044e-09, -2.64019e-13, -9.64365e-18, -1.33885e-24, -3.03209e-26, 9.72304e-31),
    37: (0.0, 2.95553e-09, 1.82366e-13, 6.50083e-18, 3.76932e-22, -2.40887e-27, 8.49451e-31),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (718.85125, 20.0, 1.50839),  # 1
    (419.7627, 10.0, None),
    (37714.38709, 22.138562, 1.50839),
    (-310.652, 0.1, None),
    (350.5668, 25.585801, 1.50839),  # 5
    (-839.94573, 0.1, None),
    (187.27742, 15.0, 1.50839),
    (129.63561, 10.193899, None),
    (185.52772, 37.726567, 1.50839),
    (-359.67498, 10.0, None),  # 10
    (-380.9284, 10.032688, 1.50839),
    (117.09613, 32.010931, None),
    (-287.9355, 10.0, 1.50839),
    (194.76378, 32.284079, None),
    (-158.72745, 10.003793, 1.50839),  # 15
    (-1178.65823, 36.540933, None),
    (-123.26109, 29.351802, 1.50839),
    (-133.12159, 1.0, None),
    (-502.15858, 25.0, 1.50839),
    (-302.23345, 0.1, None),  # 20
    (7363.85681, 43.843308, 1.50839),
    (-425.68991, 0.1, None),
    (1729.87203, 45.555947, 1.50839),
    (-600.0, 0.2, None),
    (865.80263, 40.012505, 1.50839),  # 25
    (-1554.86289, 2.156975, None),
    (509.3991, 43.360383, 1.50839),
    (99999.0, 3.749801, None),
    (378.69505, 44.864067, 1.50839),
    (3000.0, 1e-06, None),  # 30
    (308.96606, 53.780418, 1.50839),
    (506.87544, 5.0, None),
    (802.31214, 13.80146, 1.50839),
    (146.2175, 72.358454, None),
    (-229.01266, 15.0, 1.50839),  # 35
    (241.96265, 73.3895, None),
    (-309.06925, 10.0, 1.50839),
    (551.94211, 6.102207, None),
    (752.97283, 45.58118, 1.50839),
    (-416.05599, 15.0, None),  # 40
    (0.0, 15.0, None),
    (-4226.71251, 38.697035, 1.50839),
    (-420.4123, 0.1, None),
    (546.12722, 57.018027, 1.50839),
    (-752.79962, 36.208246, None),  # 45
    (-292.99042, 25.0, 1.50839),
    (-526.52023, 4.113016, None),
    (1204.71132, 54.11843, 1.50839),
    (-639.03474, 0.1, None),
    (556.47285, 50.363514, 1.50839),  # 50
    (-1972.93848, 0.1, None),
    (244.15849, 53.094475, 1.50839),
    (700.0, 0.1, None),
    (192.23824, 49.559672, 1.50839),
    (568.53429, 14.794053, None),  # 55
    (99999.0, 30.75487, 1.50839),
    (307.32702, 11.5539, None),
    (186.45334, 68.5595, 1.50839),
    (1043.9861, 27.74, None),  # 59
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
out["magnification"] = magnification(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
