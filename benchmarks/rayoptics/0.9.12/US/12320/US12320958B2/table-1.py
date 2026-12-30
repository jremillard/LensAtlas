"""Wide-angle lens, 6 elements, 3.24 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20, A22, A24, A26, A28, A30
    2: (0.0992, 0.0074337, 0.30116, -3.6901, 30.087, -153.44, 496.32, -986.17, 1096.5, -522.01, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (7.3243, -0.049471, -0.34008, 3.7907, -27.926, 129.09, -382.02, 701.12, -732.46, 332.63, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (45.8134, -0.13575, 0.72987, -7.3453, 47.005, -178.35, 402.62, -508.61, 296.78, -36.809, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (55.1603, -0.22022, 2.5257, -18.753, 85.301, -231.51, 365.85, -308.19, 112.96, -11.527, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-43.9349, -0.35359, 2.7686, -22.548, 113.66, -386.26, 894.99, -1383.0, 1293.6, -551.36, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-36.5396, -0.021961, 0.20112, -1.3633, 3.1454, -1.7148, -7.7158, 18.522, -16.463, 5.3006, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (-90.0, -0.16602, 0.92259, -9.2076, 66.218, -323.38, 1082.0, -2509.8, 4031.8, -4399.4, 3110.2, -1284.0, 234.71, 0.0, 0.0),
    9: (8.4704, -0.15083, -0.093989, 1.76, -12.62, 53.507, -148.33, 277.69, -354.17, 303.91, -168.24, 54.452, -7.8555, 0.0, 0.0),
    10: (58.0255, -0.19322, 0.44422, -1.7264, 0.35548, 18.976, -78.849, 174.7, -250.35, 245.17, -166.15, 76.844, -23.206, 4.1347, -0.33046),
    11: (-0.0203, -0.64034, 2.6591, -9.3392, 23.913, -44.713, 61.893, -63.889, 49.171, -27.965, 11.538, -3.345, 0.64454, -0.073999, 0.0038268),
    12: (-13.9831, -0.84815, 0.98985, -0.7541, 0.45257, -0.22763, 0.095079, -0.031424, 0.0078396, -0.0014243, 0.00018196, -1.5554e-05, 8.1307e-07, -2.1295e-08, 1.3745e-10),
    13: (-3.891, -0.42544, 0.60529, -0.61378, 0.45792, -0.25359, 0.10471, -0.032327, 0.0074515, -0.0012727, 0.00015841, -1.3932e-05, 8.1877e-07, -2.8806e-08, 4.5811e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.1658, None),  # 1
    (1.3864, 0.3353, 1.54),
    (3.2658, 0.1601, None),
    (-18.7402, 0.1988, 1.67),
    (-7.7177, 0.0194, None),  # 5
    (9.2968, 0.21, 1.67),
    (3.1201, 0.1872, None),
    (62.8369, 0.4855, 1.54),
    (-4.7242, 0.4777, None),
    (-10.5748, 0.4988, 1.6),  # 10
    (-2.4225, 0.2501, None),
    (1.2018, 0.3937, 1.53),
    (0.646, 0.4046, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.446, None),  # 15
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


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
