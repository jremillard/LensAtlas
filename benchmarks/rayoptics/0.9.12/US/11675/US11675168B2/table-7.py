"""Wide-angle lens, 7 elements, 2.394 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.12  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, 0.2851, -0.23474, 0.20333, -0.10613, 0.016597, 0.011707, -0.0028631, -0.0024179, 0.0007717),
    2: (0.0, 0.50174, -0.96601, 9.3908, -56.044, 203.8, -448.6, 586.97, -416.63, 121.96),
    4: (0.0, -0.088141, 0.51914, -4.7287, 19.484, -41.75, 26.512, 49.809, -84.431, 27.358),
    5: (0.0, 0.28484, -1.4719, 2.4633, 1.0123, -17.726, 45.76, -60.217, 41.675, -12.035),
    6: (0.0, 0.40559, -1.7085, 4.3305, -7.6713, 9.1342, -7.1956, 3.6439, -1.073, 0.13845),
    7: (2.7551, 0.18705, -1.1741, 3.9193, -8.4219, 11.526, -10.139, 5.6082, -1.7864, 0.25172),
    8: (0.0, 0.10618, -1.4993, 4.6611, -8.2983, 9.1685, -6.4032, 2.7755, -0.68994, 0.075003),
    9: (0.0, -0.034051, -0.54131, 1.4564, -1.9721, 1.6261, -0.83995, 0.26389, -0.045999, 0.0034029),
    10: (0.0, 0.023361, 0.10332, -0.51154, 0.83247, -0.73829, 0.39201, -0.12586, 0.022854, -0.0018208),
    11: (-9.9572, -0.043394, 0.10878, -0.14811, 0.031651, 0.10269, -0.10785, 0.046636, -0.0095561, 0.00076005),
    12: (0.0, 0.10609, -0.23455, 0.14939, -0.073101, 0.040861, -0.02105, 0.006674, -0.0010744, 6.7191e-05),
    13: (0.0, 0.11834, -0.28668, 0.21131, -0.091065, 0.024196, -0.0040023, 0.00040885, -2.4475e-05, 6.8251e-07),
    14: (-17.949, -0.094098, -0.062498, 0.086539, -0.045164, 0.013685, -0.0025612, 0.00029214, -1.8712e-05, 5.1869e-07),
    15: (-2.0924, -0.22805, 0.11302, -0.038531, 0.009249, -0.0014762, 0.00014142, -6.5825e-06, 2.7998e-08, 6.0249e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-21.52586, 0.38, 1.5438),  # 1
    (2.62003, 0.609, None),
    (0.0, 0.045, None),
    (-114.81606, 0.603, 1.5438),
    (-1.91681, 0.03, None),  # 5
    (30.22071, 0.809, 1.5438),
    (-2.53164, 0.076, None),
    (30.16984, 0.272, 1.67),
    (2.90222, 0.284, None),
    (14.12644, 0.629, 1.5438),  # 10
    (-1.78279, 0.139, None),
    (3.12015, 0.38, 1.67),
    (2.62641, 0.453, None),
    (4.19135, 0.38, 1.661),
    (1.49352, 0.6, None),  # 15
    (0.0, 0.21, 1.5168),
    (0.0, 0.135, None),  # 17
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
