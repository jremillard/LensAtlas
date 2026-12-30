"""Miniature camera lens, 7 elements, 3.74 mm, f/1.72. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.1829, 0.0048164, -0.023021, 0.15498, -0.54826, 1.0849, -1.2909, 0.90825, -0.35537, 0.059403),
    2: (-20.0622, -0.067109, -0.0059848, 0.33427, -1.0865, 1.8848, -2.0491, 1.3803, -0.52566, 0.086393),
    4: (-6.2425, -0.16274, 0.43061, -1.5606, 5.7849, -14.188, 21.667, -19.921, 10.137, -2.1943),
    5: (-1.2528, -0.080253, 0.19268, -0.29574, 1.9083, -8.0928, 18.657, -23.92, 16.203, -4.4509),
    6: (-55.6442, 0.043668, -0.25465, 0.55527, -0.45213, -3.636, 14.178, -23.633, 19.568, -6.4551),
    7: (-99.0, -0.040854, -0.13633, -0.057711, 2.005, -9.3998, 21.534, -27.898, 19.695, -5.857),
    8: (-61.3442, -0.1758, -0.10072, -0.77022, 4.3459, -10.555, 14.181, -10.959, 4.6754, -0.86484),
    9: (-61.3442, -0.094743, -0.41414, 1.2227, -3.3482, 8.1258, -13.764, 14.259, -8.1043, 1.9463),
    10: (-99.0, -0.095943, -0.13867, 0.30293, -0.3304, 0.54693, -0.90943, 0.7699, -0.29377, 0.040673),
    11: (-75.3388, -0.10166, -0.25258, 0.80035, -1.6688, 2.6405, -2.759, 1.7221, -0.57569, 0.079087),
    12: (35.566, 0.1703, -0.29779, 0.34808, -0.51913, 0.55585, -0.37079, 0.14723, -0.031691, 0.0028361),
    13: (-23.7384, 0.14209, 0.14322, -0.4109, 0.37819, -0.19282, 0.059571, -0.011178, 0.0011808, -5.4086e-05),
    14: (-91.1959, -0.08661, -0.026839, 0.095674, -0.057412, 0.015948, -0.002297, 0.00015882, -2.9746e-06, -1.1248e-07),
    15: (-7.0145, -0.081591, 0.024774, 0.0018591, -0.0056561, 0.0025195, -0.00058048, 7.5661e-05, -5.2687e-06, 1.5224e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.5325, 0.6519, 1.55),  # 1
    (5.711, 0.0829, None),
    (0.0, 0.03, None),
    (6.1587, 0.23, 1.67),
    (2.8559, 0.196, None),  # 5
    (4.3191, 0.242, 1.55),
    (8.6557, 0.1634, None),
    (73.5915, 0.1782, 1.55),
    (-96.1754, 0.2, None),
    (-99.0, 0.2201, 1.67),  # 10
    (40.5378, 0.332, None),
    (10.2546, 0.4894, 1.55),
    (-2.0331, 0.146, None),
    (42.1504, 0.5213, 1.54),
    (1.1928, 0.2858, None),  # 15
    (0.0, 0.21, 1.52),
    (0.0, 0.3811, None),  # 17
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
