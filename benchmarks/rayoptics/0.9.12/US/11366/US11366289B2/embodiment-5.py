"""Miniature camera lens, 7 elements, 5.19 mm, f/1.43. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.26  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-1.2708, -0.021047, -0.0085946, 0.0032187, 0.0019318, -0.0042306, 0.002841, -0.00094364, 0.00015932, -1.0964e-05),
    3: (-0.7267, -0.037255, -0.013535, 0.0056338, 0.0020933, -0.0040727, 0.0026791, -0.00091666, 0.00016135, -1.1538e-05),
    4: (0.3399, -0.0092023, -0.008519, 0.0010485, 0.0020331, -0.0019968, 0.001194, -0.00042247, 7.6999e-05, -5.6047e-06),
    5: (37.7101, 0.0073925, -0.0018435, -0.010433, 0.010004, -0.0051149, 0.0017314, -0.0003948, 5.4527e-05, -3.3958e-06),
    6: (0.0663, -0.059344, 0.030264, -0.030804, 0.023219, -0.011751, 0.0040339, -0.00091364, 0.00012423, -7.6281e-06),
    7: (-0.008, -0.074411, 0.030312, -0.013311, -0.0041671, 0.010986, -0.0077937, 0.0028525, -0.00054515, 4.292e-05),
    8: (65.688, -0.016568, -0.000155, -0.0036811, 0.0049224, -0.004158, 0.0020311, -0.00055586, 7.2803e-05, -2.7858e-06),
    9: (-0.6477, -0.035238, -0.0038021, 0.025744, -0.029382, 0.019074, -0.0077172, 0.0019172, -0.00026847, 1.6233e-05),
    10: (-0.8251, -0.012961, 0.032436, -0.017281, 0.0053262, -0.00051858, -0.00013427, 4.2826e-05, -4.4043e-06, 1.5987e-07),
    11: (-0.655, -0.013818, 0.029937, -0.023579, 0.012554, -0.0045209, 0.0010928, -0.00016513, 1.3845e-05, -4.8812e-07),
    12: (-1.2438, -0.0072095, -0.0040208, -0.00043407, -0.00026669, 0.00017505, -2.8743e-05, 1.6524e-06, 1.0616e-08, -2.9895e-09),
    13: (-1.631, -0.012876, 0.014338, -0.011018, 0.0037736, -0.00073288, 8.6868e-05, -6.2531e-06, 2.5108e-07, -4.3013e-09),
    14: (-1.0603, -0.17116, 0.050346, -0.0096362, 0.0014927, -0.00020155, 2.1177e-05, -1.4861e-06, 5.9529e-08, -1.0138e-09),
    15: (-1.05, -0.18328, 0.064062, -0.017011, 0.0032035, -0.0004105, 3.4601e-05, -1.8225e-06, 5.4063e-08, -6.8622e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.1618, None),  # 1
    (3.183, 0.28, 1.57),
    (3.0972, 0.2457, None),
    (3.068, 0.8981, 1.55),
    (-14.8718, 0.05, None),  # 5
    (2.9097, 0.2836, 1.68),
    (1.9308, 0.7926, None),
    (-18.2147, 0.9064, 1.55),
    (-3.4836, 0.2827, None),
    (-2.1267, 0.5559, 1.68),  # 10
    (-2.5793, 0.05, None),
    (2.6762, 0.5175, 1.55),
    (2.4813, 0.4896, None),
    (1.5596, 0.4483, 1.54),
    (1.2461, 0.4696, None),  # 15
    (0.0, 0.21, 1.52),
    (0.0, 0.84, None),  # 17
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
