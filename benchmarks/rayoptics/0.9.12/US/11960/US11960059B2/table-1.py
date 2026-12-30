"""Miniature camera lens, 7 elements, 4.34 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-1.9296, 0.033325, 0.033034, -0.11925, 0.25544, -0.33702, 0.27429, -0.13395, 0.035638, -0.0039794),
    2: (-3.906, -0.13323, 0.26425, -0.4132, 0.56259, -0.62861, 0.49222, -0.24228, 0.066527, -0.0077474),
    3: (-2.6684, -0.15022, 0.28124, -0.42108, 0.64598, -0.8416, 0.75567, -0.41242, 0.1227, -0.015211),
    4: (-1.1784, -0.036836, 0.035495, 0.13017, -0.66091, 1.5421, -2.0827, 1.6412, -0.68978, 0.11936),
    5: (0.0, -0.0083385, -0.05402, -0.21359, 0.96018, -2.2356, 3.1208, -2.5975, 1.2068, -0.24235),
    6: (-0.4172, 0.1666, -0.87488, 2.6969, -6.1212, 9.074, -8.6083, 5.0936, -1.7065, 0.24473),
    7: (0.0, 0.18179, -1.0056, 3.1682, -6.7303, 9.0882, -7.6919, 3.9684, -1.1366, 0.13772),
    8: (-0.0176, 0.0059263, -0.29251, 0.79586, -1.3849, 1.6192, -1.3125, 0.72562, -0.25119, 0.041476),
    9: (-3.0, -6.4089e-06, -0.25029, 0.26311, 0.10905, -0.55114, 0.56689, -0.27232, 0.05827, -0.003345),
    10: (-0.015, 0.070747, -0.43919, 0.65135, -0.58149, 0.33488, -0.1236, 0.028593, -0.003856, 0.00023549),
    11: (-11.9998, 0.2206, -0.40137, 0.41415, -0.34978, 0.21389, -0.087848, 0.022514, -0.0031953, 0.00018982),
    12: (-4.2663, 0.15497, -0.042596, -0.091471, 0.094819, -0.046259, 0.013292, -0.0022612, 0.0002093, -8.0945e-06),
    13: (-11.9786, -0.30073, 0.26264, -0.19357, 0.093598, -0.02755, 0.0049626, -0.00053792, 3.2343e-05, -8.3112e-07),
    14: (-6.1576, -0.14724, 0.096757, -0.051123, 0.017036, -0.0034057, 0.00039449, -2.4029e-05, 5.5139e-07, 3.6632e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.8148, 0.8568, 1.55),  # 1
    (10.8007, 0.0383, None),
    (6.1313, 0.23, 1.69),
    (3.4408, 0.3416, None),
    (200.0, 0.22, 1.65),  # 5
    (56.6495, 0.0301, None),
    (64.2486, 0.3486, 1.55),
    (-26.8513, 0.2146, None),
    (15.9248, 0.3, 1.65),
    (18.3307, 0.3019, None),  # 10
    (9.3919, 0.56, 1.55),
    (-7.3993, 0.2871, None),
    (3.3117, 0.4896, 1.56),
    (1.2605, 0.4569, None),
    (0.0, 0.1156, 1.52),  # 15
    (0.0, 0.3889, None),  # 16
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
