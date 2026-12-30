"""Miniature camera lens, 7 elements, 6.56 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.33  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.6965, -0.00044761, -0.00060994, 0.0001646, -0.0001128, 3.3652e-05, -7.5923e-06, 1.1172e-06, -8.5072e-08, 2.5428e-09),
    2: (-99.0, 0.024544, -0.02968, 0.015334, -0.0049269, 0.0010406, -0.00014533, 1.2995e-05, -6.7492e-07, 1.5521e-08),
    3: (82.3215, 0.034547, -0.036207, 0.02059, -0.0068932, 0.0014734, -0.00020193, 1.6855e-05, -7.5568e-07, 1.2843e-08),
    4: (-2.4564, 0.029701, -0.032122, 0.017167, -0.0037275, -0.00015537, 0.00028027, -6.6112e-05, 6.937e-06, -2.8448e-07),
    5: (-6.77, 0.01687, -0.018722, 0.003671, 0.0028182, -0.001845, 0.00049037, -6.8314e-05, 4.7424e-06, -1.226e-07),
    6: (52.2613, 0.0026503, -0.044725, 0.04301, -0.019082, 0.0045056, -0.00052887, 1.4042e-05, 2.8055e-06, -2.007e-07),
    7: (8.7258, 0.019714, -0.054511, 0.052273, -0.023888, 0.0057864, -0.00072188, 3.6701e-05, 0.0, 0.0),
    8: (99.0, 0.0019193, -0.0076508, 0.0051276, -0.002855, 0.00096138, -0.00016224, 1.073e-05, 0.0, 0.0),
    9: (-5.1737, -0.032335, 0.017988, -0.0048682, -0.00090796, 0.0012225, -0.00034019, 3.1592e-05, 0.0, 0.0),
    10: (0.5028, -0.063239, 0.024287, -0.0097436, 0.001338, 7.4451e-05, 4.3866e-05, -4.8751e-05, 0.0, 0.0),
    11: (99.0, -0.025476, 0.0014637, -0.0061258, 0.0032277, -0.001209, 0.00012546, 0.0, 0.0, 0.0),
    12: (24.4852, -0.026412, 0.011479, -0.015077, 0.014092, -0.0088847, 0.0033767, -0.00070314, 6.2791e-05, 0.0),
    13: (48.2357, -0.082945, 0.02543, -0.0092961, 0.0044787, -0.0018044, 0.00039525, -3.1655e-05, 0.0, 0.0),
    14: (-29.5939, -0.039105, 0.0059804, -0.00041502, -0.00023951, 7.1609e-05, -8.6953e-06, 4.3216e-07, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.3535, 1.3379, 1.55),  # 1
    (10.4995, 0.1, None),
    (25.6925, 0.45, 1.67),
    (6.9307, 0.1043, None),
    (3.6363, 0.8979, 1.55),  # 5
    (17.5413, 0.025, None),
    (8.6754, 0.792, 1.55),
    (350.0, 0.025, None),
    (3.3985, 0.38, 1.67),
    (2.0504, 0.9033, None),  # 10
    (-200.0, 0.7417, 1.67),
    (-9.4256, 0.5752, None),
    (-14.6379, 0.75, 1.55),
    (4.7064, 0.1603, None),
    (0.0, 0.21, 1.52),  # 15
    (0.0, 0.5473, None),  # 16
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
