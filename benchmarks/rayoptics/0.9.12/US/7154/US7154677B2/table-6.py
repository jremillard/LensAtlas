"""Lithography lens for 157 nm, NA 0.85, 4 aspheric surfaces. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 157.63  # nm
STOP = 44
EPD = 1.0  # no value depends on it
DISTANCE = 22.7761  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    10: (79.80946, -2.135364e-07, 5.6257e-11, -3.9122939e-15, -2.4089766e-19, 3.0268982e-23, 1.437923e-26),
    18: (-1.660595, -1.2449719e-08, -3.9565e-11, -1.0241741e-15, -1.9631485e-18, 1.1604236e-21, -4.669584e-25),
    26: (-0.1614147, 1.4130608e-08, -9.747553e-13, 2.0478684e-16, -1.7732262e-19, 2.9715991e-23, -1.9032581e-27),
    57: (0.0, -1.8139679e-08, 2.6109069e-12, 2.3340548e-15, 2.9943791e-19, -1.3596787e-21, 2.1788235e-25),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-125.95821, 3.641, 1.5587782),  # 1
    (243.24465, 5.2309, None),
    (2472.77263, 9.2265, 1.5587782),
    (-132.46523, 0.3958, None),
    (544.60759, 8.6087, 1.5587782),  # 5
    (-188.98512, 0.6007, None),
    (180.26444, 10.3984, 1.5587782),
    (-394.70139, 0.4244, None),
    (101.06312, 12.8236, 1.5587782),
    (-691.58627, 0.5111, None),  # 10
    (135.75849, 3.1245, 1.5587782),
    (57.03094, 16.2396, None),
    (-268.26919, 5.9149, 1.5587782),
    (116.53669, 10.9654, None),
    (-142.54676, 3.2195, 1.6590812),  # 15
    (100.09171, 16.1921, None),
    (-83.03185, 3.2311, 1.6590812),
    (-453.73264, 5.1711, None),
    (-167.92924, 12.056, 1.5587782),
    (-93.29791, 0.4204, None),  # 20
    (-1270.46545, 24.2891, 1.5587782),
    (-90.8954, 1.1471, None),
    (266.81271, 25.6379, 1.5587782),
    (-171.23687, 0.3519, None),
    (82.41217, 26.8409, 1.5587782),  # 25
    (529.17259, 0.5132, None),
    (81.87977, 8.2278, 1.5587782),
    (64.06536, 22.9801, None),
    (-259.83061, 3.3437, 1.6590812),
    (124.29419, 13.5357, None),  # 30
    (-197.29109, 3.0, 1.6590812),
    (87.83707, 24.5613, None),
    (-64.97274, 4.617, 1.6590812),
    (1947.71288, 9.3909, None),
    (-182.16003, 7.8052, 1.5587782),  # 35
    (-118.8295, 0.3753, None),
    (-633.93522, 19.7976, 1.5587782),
    (-115.14087, 0.3706, None),
    (2647.04517, 19.8039, 1.5587782),
    (-197.41705, 2.7167, None),  # 40
    (668.45083, 30.1057, 1.5587782),
    (-322.45899, 0.0001, None),
    (0.0, 0.3948, None),
    (0.0, 0.0, None),
    (395.84774, 16.8734, 1.5587782),  # 45
    (-635.79877, 0.35, None),
    (165.2888, 28.1341, 1.5587782),
    (-698.21798, 15.6657, None),
    (-175.54365, 7.9803, 1.6590812),
    (-571.27581, 9.7972, None),  # 50
    (-265.73712, 11.6714, 1.5587782),
    (-156.05301, 0.35, None),
    (79.45912, 22.6348, 1.5587782),
    (199.2646, 0.35, None),
    (67.01872, 15.8836, 1.5587782),  # 55
    (140.01631, 8.605, None),
    (2265.71693, 4.0939, 1.6590812),
    (167.0605, 2.0915, None),
    (102.24013, 24.5664, 1.5587782),
    (662.00756, 9.474, None),  # 60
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
