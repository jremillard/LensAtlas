"""Miniature camera lens, 8 elements, 6.87 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.34  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-0.5374, 0.01294, -0.01686, 0.02797, -0.02681, 0.0161, -0.005909, 0.001242, -0.0001241, 2.776e-06),
    3: (0.0, 0.0334, -0.08024, 0.1486, -0.1701, 0.1274, -0.062, 0.01886, -0.003248, 0.00024),
    4: (-1.167, 0.004776, -0.08629, 0.1655, -0.1931, 0.1471, -0.07271, 0.02246, -0.003931, 0.0002969),
    5: (-1.894, -0.01023, 0.0107, -0.04505, 0.09134, -0.1001, 0.06511, -0.02507, 0.005284, -0.0004695),
    6: (0.0, 0.02727, -0.03508, 0.08738, -0.1218, 0.1073, -0.06003, 0.02075, -0.004055, 0.0003447),
    7: (0.0, 0.002214, 0.01315, -0.02608, 0.03721, -0.0327, 0.01769, -0.005551, 0.0008785, -4.674e-05),
    8: (0.0, -0.06407, 0.08217, -0.1664, 0.1941, -0.1472, 0.07108, -0.02083, 0.003346, -0.0002235),
    9: (0.0, -0.04943, -0.004383, 0.05733, -0.1114, 0.1086, -0.06295, 0.02198, -0.004246, 0.0003476),
    10: (0.0, -0.1538, 0.1755, -0.2075, 0.1759, -0.1021, 0.03901, -0.009336, 0.001291, -8.158e-05),
    11: (0.0, -0.1294, 0.1133, -0.09324, 0.04872, -0.01549, 0.002705, -0.0001486, -2.18e-05, 2.749e-06),
    12: (0.0, 0.02282, 0.02559, -0.03259, 0.01737, -0.005881, 0.001308, -0.0001843, 1.477e-05, -5.044e-07),
    13: (0.0, -0.01284, 0.02131, -0.007359, 0.0003122, 0.0003783, -0.0001106, 1.447e-05, -9.516e-07, 2.547e-08),
    14: (-2.759, -0.02262, 0.005172, -0.005306, 0.002048, -0.0004224, 4.947e-05, -3.203e-06, 1.041e-07, -1.271e-09),
    15: (0.0, 0.01615, -0.0146, 0.002115, 9.085e-05, -8.368e-05, 1.325e-05, -1.006e-06, 3.83e-08, -5.84e-10),
    16: (-0.3463, -0.1079, 0.03551, -0.007633, 0.001042, -8.978e-05, 4.886e-06, -1.636e-07, 3.084e-09, -2.504e-11),
    17: (-8.507, -0.0535, 0.01495, -0.00324, 0.0004807, -4.658e-05, 2.851e-06, -1.061e-07, 2.188e-09, -1.903e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.645, None),  # 1
    (2.755, 0.722, 1.5445),
    (12.008, 0.033, None),
    (3.323, 0.376, 1.6707),
    (2.272, 0.21, None),  # 5
    (6.682, 0.678, 1.5445),
    (86.149, 0.555, None),
    (-11.824, 0.294, 1.5445),
    (-22.001, 0.32, None),
    (-11.583, 0.326, 1.6707),  # 10
    (-139.637, 0.353, None),
    (-11.532, 0.559, 1.6142),
    (-14.437, 0.03, None),
    (2.415, 0.56, 1.5348),
    (4.704, 0.674, None),  # 15
    (5.673, 0.701, 1.5348),
    (2.379, 0.974, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.348, None),  # 19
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
