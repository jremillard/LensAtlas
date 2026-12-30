"""Miniature camera lens, 6 elements, 4.22 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (0.0, -0.008268028, 0.0369762, -0.07700035, 0.09599336, -0.07559051, 0.03792653, -0.008782116),
    3: (0.0, -0.03235915, 0.0002415139, 0.05269053, -0.08022825, 0.07606789, -0.03816119, 0.006185547),
    4: (0.0, -0.1996512, 0.2388609, -0.2326413, 0.2651867, -0.2304539, 0.1042484, -0.01939389),
    5: (0.0, -0.1919046, 0.1903164, -0.1438226, 0.07277443, -0.02439452, 0.003254213, -0.001540762),
    6: (0.0, -0.04503074, -0.02267729, -0.02806062, -0.07649227, 0.1435974, -0.09576872, 0.02379355),
    7: (0.0, -0.0935742, 0.1200782, -0.2471575, 0.2016857, -0.06791631, 0.003869233, 0.0008767168),
    8: (0.0, -0.1492243, 0.08852282, -0.01066496, -0.08557217, 0.1531813, -0.09255481, 0.0),
    9: (83.38731, -0.1090335, 0.1291266, -0.2054398, 0.1865652, -0.06547987, 0.004712124, 0.0),
    10: (0.0, 0.04671484, -0.09797209, 0.06263808, -0.0283167, 0.00835518, -0.00123983, 0.0),
    11: (0.0, 0.0919204, -0.09883991, 0.04109957, -0.01018395, 0.001615395, 4.925847e-05, 0.0),
    12: (1.507117, -0.329691, 0.1375135, -0.06035826, 0.0182674, -0.002116929, 0.0, 0.0),
    13: (-3.949105, -0.1627701, 0.09166222, -0.03435914, 0.008031753, -0.001125886, 8.628685e-05, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.36344, None),  # 1
    (2.034755, 0.545098, 1.544503),
    (11.2138, 0.182421, None),
    (6.930927, 0.2, 1.661172),
    (2.631625, 0.198902, None),  # 5
    (3.849385, 0.3, 1.661172),
    (3.7299804, 0.100421, None),
    (5.094859, 0.459617, 1.544503),
    (-12.52242, 0.778235, None),
    (17.26171, 0.763362, 1.544503),  # 10
    (-3.281396, 0.275756, None),
    (3.291155, 0.468915, 1.534809),
    (1.050556, 0.5, None),
    (0.0, 0.15, 1.516798),
    (0.0, 0.383663, None),  # 15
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
