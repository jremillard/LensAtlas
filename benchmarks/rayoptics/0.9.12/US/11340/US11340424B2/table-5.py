"""Miniature camera lens, 8 elements, 4.547 mm, f/1.894. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-1.0527, 0.024, 0.0004, 0.0176, -0.0511, 0.0859, -0.0894, 0.0551, -0.0189, 0.0026),
    2: (2.464, -0.0334, 0.0079, 0.0169, -0.0671, 0.104, -0.0913, 0.0406, -0.0059, -0.0007),
    3: (-3.9564, -0.0891, 0.1171, -0.2214, 0.6356, -1.2698, 1.595, -1.2099, 0.5092, -0.0912),
    4: (-6.3176, -0.064, 0.0917, -0.1186, 0.3378, -0.7503, 1.0771, -0.9245, 0.4342, -0.0839),
    5: (-10.0227, -0.0453, 0.0198, -0.2525, 0.7692, -1.5366, 1.9349, -1.4773, 0.6224, -0.1093),
    6: (-1.0507, -0.0876, 0.0818, -0.2623, 0.4925, -0.7349, 0.7568, -0.4905, 0.1808, -0.0292),
    7: (6.3198, -0.231, 0.2084, -0.6437, 1.5296, -2.442, 2.4915, -1.5513, 0.5369, -0.0793),
    8: (-14.3136, -0.1739, 0.1175, -0.2725, 0.5102, -0.6283, 0.5049, -0.2517, 0.0697, -0.008),
    9: (-27.3339, -0.0356, 0.0524, -0.127, 0.1336, -0.0873, 0.0443, -0.0181, 0.0046, -0.0005),
    10: (-1.379, 0.1147, -0.1666, 0.1285, -0.0702, 0.0321, -0.0105, 0.002, -0.0002, 0.0),
    11: (-2.3975, 0.0725, -0.1599, 0.1134, -0.0594, 0.0225, -0.0055, 0.0008, -0.0001, 0.0),
    12: (4.6394, -0.0117, 0.0176, -0.0117, 0.0036, -0.0006, 0.0001, 0.0, 0.0, 0.0),
    13: (-6.6295, 0.0448, -0.0659, 0.0421, -0.0154, 0.0034, -0.0004, 0.0, 0.0, 0.0),
    14: (-36.8215, 0.1343, -0.1734, 0.1078, -0.0384, 0.0082, -0.0011, 0.0001, 0.0, 0.0),
    15: (-98.5085, -0.097, 0.0023, 0.0513, -0.0318, 0.0092, -0.0015, 0.0001, 0.0, 0.0),
    16: (-1.2345, -0.1896, 0.0978, -0.0346, 0.0084, -0.0014, 0.0002, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.783, 0.679, 1.546),  # 1
    (8.209, 0.176, None),
    (18.872, 0.23, 1.677),
    (4.595, 0.24, None),
    (7.227, 0.464, 1.546),  # 5
    (15.494, 0.177, None),
    (6.258, 0.256, 1.677),
    (6.172, 0.373, None),
    (-6.342, 0.627, 1.546),
    (-1.623, 0.025, None),  # 10
    (-9.06, 0.23, 1.546),
    (-8.975, 0.029, None),
    (-7.785, 0.403, 1.546),
    (-8.349, 0.23, None),
    (-5.308, 0.345, 1.546),  # 15
    (2.094, 0.156, None),
    (0.0, 0.21, 1.518),
    (0.0, 0.644, None),  # 18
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
