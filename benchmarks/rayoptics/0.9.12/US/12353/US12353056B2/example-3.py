"""Camera lens, 7 elements, 4.69 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20, A22, A24, A26, A28, A30
    1: (-2.178, 0.01117, -0.1436, 0.6276, -1.532, 1.827, 0.4467, -5.282, 9.208, -9.042, 5.714, -2.375, 0.6299, -0.0969, 0.006591),
    2: (-48.096, -0.0189, 0.1085, -1.022, 5.173, -16.44, 35.41, -53.97, 59.35, -47.35, 27.15, -10.9, 2.91, -0.4635, 0.03332),
    3: (41.122, -0.03759, -0.01996, 0.5811, -2.954, 9.066, -17.34, 18.82, -5.209, -16.16, 27.13, -21.43, 9.733, -2.446, 0.265),
    4: (13.842, -0.04014, -0.5809, 8.834, -77.5, 426.0, -1575.0, 4083.0, -7569.0, 10100.0, -9631.0, 6402.0, -2818.0, 738.1, -87.07),
    5: (0.0, -0.05977, 0.979, -12.35, 99.13, -535.7, 2019.0, -5419.0, 10480.0, -14600.0, 14520.0, -10040.0, 4581.0, -1240.0, -150.8),
    6: (0.0, -0.02542, -0.002039, 0.5145, -4.76, 21.81, -61.16, 112.4, -138.1, 112.7, -58.64, 17.6, -2.322, 0.0, 0.0),
    7: (0.0, -0.1017, 0.2137, -0.5878, -3.735, 40.56, -183.7, 512.4, -964.2, 1264.0, -1158.0, 729.7, -301.3, 73.49, -8.032),
    8: (0.0, -0.09757, 0.04119, -0.5312, 3.929, -14.37, 34.5, -58.18, 70.44, -61.43, 38.18, -16.47, 4.674, -0.7829, 0.05843),
    9: (-32.144, -0.1753, -0.3288, 2.319, -6.963, 13.5, -18.17, 17.22, -11.44, 5.193, -1.533, 0.2644, -0.02017, 0.0, 0.0),
    10: (0.0, -0.2244, -0.1698, 1.177, -3.049, 5.149, -6.119, 5.21, -3.182, 1.379, -0.4135, 0.08203, -0.009887, 0.0006022, -1.028e-05),
    11: (5.34, 0.04125, -0.1872, 0.3707, -0.5642, 0.6228, -0.4995, 0.2904, -0.1223, 0.03711, -0.007989, 0.001187, -0.0001155, 6.608e-06, -1.686e-07),
    12: (-6.079, 0.05888, -0.02315, 0.02338, -0.04179, 0.0488, -0.03964, 0.02246, -0.008888, 0.002467, -0.0004783, 6.344e-05, -5.488e-06, 2.791e-07, -6.329e-09),
    13: (0.0, -0.2585, 0.1884, -0.1128, 0.05507, -0.01989, 0.005176, -0.0009751, 0.000134, -1.346e-05, 9.766e-07, -4.993e-08, 1.706e-09, -3.501e-11, 3.262e-13),
    14: (-5.08, -0.1833, 0.155, -0.09782, 0.04492, -0.01499, 0.003661, -0.0006589, 8.76e-05, -8.562e-06, 6.061e-07, -3.018e-08, 1.001e-09, -1.982e-11, 1.772e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.9556, 0.6505, 1.544),  # 1
    (6.835, 0.1115, None),
    (11.3015, 0.22, 1.671),
    (5.1122, 0.1685, None),
    (8.5613, 0.316, 1.535),  # 5
    (-113.3678, 0.3189, None),
    (-15.3166, 0.22, 1.671),
    (-141.0079, 0.2777, None),
    (6.3283, 0.22, 1.614),
    (4.063, 0.3069, None),  # 10
    (6.2159, 0.4633, 1.567),
    (-3.8296, 0.7559, None),
    (25.0009, 0.4808, 1.535),
    (1.653, 0.18, None),
    (0.0, 0.11, 1.517),  # 15
    (0.0, 0.7, None),  # 16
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
