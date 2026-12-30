"""Miniature camera lens, 9 elements, 5.88 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.3  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.2359, -0.0004735, -0.0004184, 0.0005773, -0.0005665, 0.0002054, -1.219e-05, -1.03e-06),
    2: (0.0, -0.01781, 0.02246, -0.01424, 0.004937, -0.0007538, -4.167e-05, 1.767e-05),
    3: (-18.16, -0.02277, 0.02348, -0.0136, 0.004899, -0.0009401, 0.0001751, -2.494e-05),
    4: (-11.62, 0.02104, -0.01432, 0.01168, -0.005501, 0.001998, -0.0003983, 0.000199),
    5: (0.0, -0.005065, -0.001621, 0.0005205, 0.0003474, 0.0001563, 0.0001331, -1.806e-06),
    6: (0.0, -0.004776, -3.422e-05, 0.0007222, 0.0003895, 0.0001813, 4.494e-05, -1.915e-05),
    7: (0.0, -0.01765, -0.0112, 4.364e-05, -0.0002128, 0.0004111, 0.000146, -1.651e-05),
    8: (0.0, -0.0112, -0.01252, -0.001325, 0.0002591, 0.0001849, 7.335e-05, -7.731e-05),
    9: (0.0, -0.01815, -0.002606, 0.001489, 8.009e-05, 6.011e-05, -3.984e-07, -3.04e-05),
    10: (0.0, -0.03678, 9.728e-05, 0.001481, 0.0005128, 6.294e-05, -3.862e-05, 2.785e-06),
    11: (0.0, -0.04536, -0.001, -0.002482, 1.971e-05, 0.0003159, 3.886e-05, -1.79e-05),
    12: (0.0, -0.06524, 0.01008, -0.002172, -0.001305, 0.001123, -0.0002895, 2.099e-05),
    13: (0.6137, -0.006764, 0.02134, -0.01227, 0.004152, -0.0006804, 2.918e-05, 2.303e-06),
    14: (-3.108, -0.01594, 0.01589, -0.008479, 0.002353, -0.000306, 1.674e-05, -4.796e-07),
    15: (0.0, -0.02833, 0.001091, -0.001408, 0.0003125, -5.304e-05, 5.681e-06, -3.522e-07),
    16: (0.0, -0.004972, -0.0008972, -0.0005189, 0.0001141, -7.999e-06, -2.986e-08, 2.332e-08),
    17: (0.0, -0.0699, 0.01525, -0.001781, 0.0001448, -8.461e-06, 3.136e-07, -6.434e-09),
    18: (-4.288, -0.04503, 0.01155, -0.002092, 0.000237, -1.595e-05, 5.789e-07, -8.704e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.52, 0.779, 1.5443),  # 1
    (30.841, 0.061, None),
    (5.199, 0.322, 1.6707),
    (3.192, 0.232, None),
    (6.256, 0.25, 1.6707),  # 5
    (5.634, 0.353, None),
    (1465.518, 0.3, 1.5443),
    (52.649, 0.029, None),
    (34.457, 0.387, 1.5443),
    (-14.348, 0.388, None),  # 10
    (-420.304, 0.384, 1.5443),
    (62.959, 0.168, None),
    (-2.961, 0.25, 1.6707),
    (-3.224, 0.03, None),
    (4.309, 0.774, 1.5443),  # 15
    (13.735, 0.616, None),
    (127.049, 0.983, 1.5443),
    (2.824, 0.25, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.45, None),  # 20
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
