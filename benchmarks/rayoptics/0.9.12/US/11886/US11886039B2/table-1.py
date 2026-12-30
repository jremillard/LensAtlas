"""Miniature camera lens, 6 elements, 4.57 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.0052, -0.00835, 0.11026, -0.69197, 2.4816, -5.4173, 7.3074, -5.9735, 2.7134, -0.53011),
    2: (0.0, -0.0778, 0.17922, -0.69534, 1.6663, -1.9136, -0.15589, 2.8819, -2.8577, 0.91663),
    3: (17.982, -0.04121, 0.09834, 0.51509, -3.2478, 10.033, -18.508, 20.43, -12.375, 3.1534),
    4: (7.974, -0.02098, 0.50136, -2.7444, 15.053, -53.903, 121.45, -165.19, 123.9, -39.085),
    5: (-4.4768, -0.20202, 0.33617, -1.6836, 6.7484, -18.856, 33.553, -35.691, 20.146, -4.3045),
    6: (-0.757, -0.17958, 0.29551, -1.5876, 6.0703, -15.444, 24.636, -23.728, 12.565, -2.7788),
    7: (85.762, -0.13207, 0.070415, 0.063512, -0.74845, 2.6013, -5.0099, 5.4352, -3.1518, 0.75759),
    8: (-97.8682, -0.15162, 0.080239, 0.066547, -0.24494, 0.41685, -0.38949, 0.19735, -0.0513, 0.005383),
    9: (7.1754, -0.10637, -0.02241, -0.01739, 0.044904, -0.03594, 0.017387, -0.00498, 0.000757, -4.7e-05),
    10: (16.7975, -0.0323, -0.05271, 0.034669, -0.01203, 0.001947, 0.000264, -0.0002, 3.96e-05, -2.7e-06),
    11: (-11.007, -0.07399, 0.056457, -0.02622, 0.007491, -0.00133, 0.00015, -1e-05, 4.17e-07, -7.3e-09),
    12: (9.003, -0.04022, 0.003809, 0.005904, -0.00326, 0.000805, -0.00012, 9.94e-06, -4.8e-07, 1.01e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.366, 0.6985, 1.55),  # 1
    (5.1444, 0.0951, None),
    (-38.2483, 0.2725, 1.67),
    (7.1036, 0.1937, None),
    (7.7629, 0.28, 1.55),  # 5
    (6.5756, 0.2257, None),
    (-10.5877, 0.299, 1.65),
    (-6.95, 0.6097, None),
    (7.9887, 0.464, 1.67),
    (14.0827, 0.6203, None),  # 10
    (-2.3773, 0.55, 1.54),
    (61.4451, 0.1495, None),
    (0.0, 0.11, 1.52),
    (0.0, 0.266, None),  # 14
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
