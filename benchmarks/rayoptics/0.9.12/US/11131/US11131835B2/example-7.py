"""Miniature camera lens, 5 elements, 3.84 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-0.2776046, -0.02347455, 0.3974147, -1.653135, 4.136272, -5.911851, 4.534197, -1.45, 0.0, 0.0),
    3: (0.0, -0.05522808, -0.2325356, 1.521647, -3.962309, 5.848236, -4.707164, 1.518074, 0.0, 0.0),
    4: (9.997729, -0.1647363, 0.4720793, -0.5343987, 0.5348554, -0.1476397, -0.4039318, 0.2793116, 0.0, 0.0),
    5: (-3.768602, -0.01278209, 0.09002267, 1.672329, -6.849645, 15.48029, -18.4046, 9.536054, 0.0, 0.0),
    6: (0.0, 0.03210278, -3.453674, 30.32077, -163.2323, 553.798, -1185.504, 1551.227, -1130.539, 350.0),
    7: (0.0, -0.1546732, 0.4044886, -2.813012, 10.2688, -21.78576, 28.02871, -21.17238, 8.560366, -1.423785),
    8: (0.0, 0.04214229, -0.3399513, 0.6799886, -0.9334996, 0.8435352, -0.4459325, 0.1284441, -0.01781859, 0.0008241165),
    9: (-5.746661, -0.1646906, 0.2470854, -0.480628, 0.6482495, -0.4883146, 0.2121066, -0.05321488, 0.007159626, -0.0003992068),
    10: (-0.8585933, -0.0710254, -0.1399207, 0.25905, -0.1772498, 0.06752769, -0.01559452, 0.002175661, -0.0001691344, 5.633624e-06),
    11: (-8.108418, -0.1461866, 0.08385831, -0.03488984, 0.009256221, -0.001240191, -2.782825e-05, 3.369285e-05, -4.128892e-06, 1.647107e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.4039, None),  # 1
    (1.2331, 0.5926, 1.544),
    (4.4593, 0.0832, None),
    (7.1198, 0.205, 1.671),
    (3.0207, 0.2947, None),  # 5
    (0.0, 0.3167, 1.661),
    (0.0, 0.4208, None),
    (-3.738, 0.6692, 1.544),
    (-1.1355, 0.255, None),
    (-4.9685, 0.4149, 1.535),  # 10
    (1.5299, 0.3, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.5513, None),  # 13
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
