"""Lithography lens for 248 nm, NA 0.85, 4 aspheric surfaces. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 248.38  # nm
STOP = 44
EPD = 1.0  # no value depends on it
DISTANCE = 41.9853  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    10: (270.12883, -4.8014089e-08, 3.007583e-12, 3.4922943e-17, 2.6946301e-20, -5.8250631e-24, 6.8991391e-28),
    18: (-4.1249481, -3.8239182e-09, -1.4976009e-12, -2.5206193e-17, -7.8282128e-21, 1.30178e-24, -1.4205614e-28),
    26: (2.632011, 2.7448935e-09, -1.8100074e-13, 5.8696756e-18, -5.8955753e-22, 1.6526308e-26, -2.5708759e-31),
    57: (96865.859, -4.2411179e-09, 1.2306068e-13, 6.9229786e-18, 8.0135737e-21, -1.402254e-24, 7.9827308e-29),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-265.92659, 6.0, 1.50838),  # 1
    (857.92226, 5.9813, None),
    (-2654.6927, 14.4343, 1.50838),
    (-244.6569, 0.75, None),
    (1038.40194, 15.9955, 1.50838),  # 5
    (-333.95446, 0.75, None),
    (359.47552, 18.5128, 1.50838),
    (-532.67816, 0.75, None),
    (213.38035, 21.4562, 1.50838),
    (-1441.22634, 0.75, None),  # 10
    (261.90156, 6.5306, 1.50838),
    (115.92184, 28.4856, None),
    (-267.2104, 6.0, 1.50838),
    (175.09702, 23.2443, None),
    (-213.08557, 6.0, 1.50838),  # 15
    (199.61141, 30.8791, None),
    (-158.73046, 6.0337, 1.50838),
    (-1108.92217, 10.9048, None),
    (-314.37706, 20.6413, 1.50838),
    (-169.59197, 0.8014, None),  # 20
    (-3239.97175, 43.6396, 1.50838),
    (-168.44726, 0.75, None),
    (495.4191, 48.8975, 1.50838),
    (-288.85737, 0.75, None),
    (153.24868, 48.7613, 1.50838),  # 25
    (920.32139, 0.75, None),
    (163.02602, 15.711, 1.50838),
    (124.9761, 44.2664, None),
    (-422.99493, 6.0, 1.50838),
    (184.6062, 31.4986, None),  # 30
    (-241.93022, 6.0, 1.50838),
    (168.30899, 51.3978, None),
    (-117.4313, 6.5332, 1.50838),
    (2476.47953, 21.4666, None),
    (-311.36041, 15.2223, 1.50838),  # 35
    (-221.58556, 0.75, None),
    (-934.37047, 37.6761, 1.50838),
    (-216.75809, 0.75, None),
    (3623.94786, 39.6266, 1.50838),
    (-370.69232, 1.1289, None),  # 40
    (1209.82944, 39.1543, 1.50838),
    (-613.71745, 0.0, None),
    (0.0, 0.75, None),
    (0.0, 0.0, None),
    (709.88915, 36.2662, 1.50838),  # 45
    (-1035.75796, 0.75, None),
    (313.44889, 58.8, 1.50838),
    (-1046.56219, 28.7484, None),
    (-328.6779, 15.0, 1.50838),
    (-1283.32936, 14.7084, None),  # 50
    (-540.24577, 23.9839, 1.50838),
    (-305.19883, 0.751, None),
    (152.28321, 42.3546, 1.50838),
    (384.50964, 0.7531, None),
    (124.66784, 31.8554, 1.50838),  # 55
    (279.60513, 16.6796, None),
    (-28987.53974, 7.4387, 1.50838),
    (316.02224, 0.8631, None),
    (180.51161, 54.1269, 1.50838),
    (1341.25511, 15.0, None),  # 60
    (0.0, 0.0001, None),  # 61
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
