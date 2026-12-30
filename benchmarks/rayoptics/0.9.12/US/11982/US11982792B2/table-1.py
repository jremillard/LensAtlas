"""Wide-angle lens, 6 elements, 2.72 mm, f/2.42. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.13  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-99.0, -0.18923, 0.31067, -4.6074, 49.599, -348.52, 1566.2, -4293.1, 6509.1, -4178.3),
    2: (3.0783, -0.31598, 0.41345, -2.6978, 22.664, -77.938, 56.142, 541.73, -1732.2, 1591.2),
    3: (45.8166, -0.3003, 1.0335, -17.425, 166.58, -943.88, 3330.0, -7057.3, 8180.0, -3977.5),
    4: (0.0093, 0.043642, -0.51742, 4.3886, -33.632, 151.89, -412.94, 670.78, -602.31, 229.51),
    5: (0.9351, -0.31771, 0.6757, -2.7851, 8.247, -15.576, 19.164, -14.966, 6.697, -1.2899),
    6: (-0.0022, -0.44976, 0.88341, -2.3658, 4.1115, -1.9523, -9.814, 28.351, -38.418, 29.743),
    7: (-91.1327, -0.55382, 1.8025, -3.2973, -2.8597, 31.356, -78.188, 104.34, -80.896, 34.423),
    8: (-1.4146, -0.96566, 2.7588, -4.9938, 5.7629, -6.6775, 11.27, -16.308, 14.966, -8.1905),
    9: (-2.3822, -0.44094, -0.29928, 7.1093, -24.864, 51.025, -78.752, 99.363, -97.89, 68.807),
    10: (-1.0, -0.1707, 1.2043, -4.2084, 11.63, -26.027, 47.557, -69.297, 77.028, -62.693),
    11: (-1.0246, -0.71414, 1.5976, -2.7675, 3.4497, -3.2118, 2.2926, -1.2667, 0.54095, -0.17671),
    12: (-1.0, -1.1156, 1.9123, -2.7038, 2.8425, -2.1865, 1.2333, -0.51247, 0.15708, -0.035343),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (15.5178, 0.2409, 1.62),  # 1
    (7.9261, 0.03, None),
    (7.6774, 0.4896, 1.55),
    (-1.2998, 0.03, None),
    (2.4018, 0.235, 1.67),  # 5
    (1.307, 0.4237, None),
    (-49.3392, 0.25, 1.62),
    (3.1661, 0.1432, None),
    (-6.6517, 0.7074, 1.55),
    (-0.8605, 0.03, None),  # 10
    (1.6477, 0.4987, 1.54),
    (0.6984, 0.5466, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.5154, None),  # 14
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
