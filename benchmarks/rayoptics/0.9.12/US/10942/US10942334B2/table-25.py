"""Miniature camera lens, 7 elements, 3.82 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.1366, -0.02262, 0.10553, -0.37553, 0.78141, -1.0466, 0.88543, -0.46094, 0.13307, -0.01616),
    2: (-14.5353, -0.06004, -0.01033, 0.20487, -0.61586, 1.0285, -1.0673, 0.6738, -0.23631, 0.035264),
    3: (3.0678, -0.12715, 0.19884, -0.50188, 1.9033, -4.6772, 6.9937, -6.2273, 3.0508, -0.63124),
    4: (-3.4649, -0.07251, -0.06999, 1.4853, -7.8475, 25.424, -51.81, 64.338, -44.436, 13.136),
    5: (99.0, -0.08496, 0.12516, -1.1373, 4.4366, -10.823, 16.138, -13.829, 5.784, -0.64253),
    6: (61.8981, -0.21479, 0.53499, -2.403, 6.3186, -10.998, 0.1264, -8.9673, 3.4515, -0.53232),
    7: (22.6435, -0.32318, 0.68338, -2.2423, 4.2313, -4.432, 1.5752, 1.8228, -2.3198, 0.77517),
    8: (-49.7187, -0.2193, 0.25688, 0.00322, -1.6873, 4.5341, -6.1466, 4.767, -2.0287, 0.37102),
    9: (83.6636, -0.17134, 0.12516, 0.34906, -1.4318, 2.0855, -1.6302, 0.72452, -0.17717, 0.020883),
    10: (14.4277, -0.17822, -0.09183, 0.69725, -1.395, 1.4778, -0.91275, 0.33653, -0.06936, 0.006129),
    11: (44.6883, -0.00865, -0.3751, 0.79218, -0.91083, 0.48218, -0.0214, -0.10577, 0.049792, -0.00739),
    12: (-11.4462, 0.005181, -0.14263, 0.35248, -0.43468, 0.30218, -0.12372, 0.02973, -0.0039, 0.000215),
    13: (-1.3309, -0.30314, 0.32065, -0.27383, 0.19151, -0.08763, 0.024717, -0.00417, 0.000388, -1.5e-05),
    14: (-16.1993, -0.15355, 0.13084, -0.08777, 0.041201, -0.01315, 0.002738, -0.00035, 2.46e-05, -7e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.6562, 0.6938, 1.55),  # 1
    (7.0991, 0.1333, None),
    (6.6566, 0.2326, 1.67),
    (3.9957, 0.2121, None),
    (33.3863, 0.4559, 1.55),  # 5
    (-8.682, 0.07, None),
    (-32.6449, 0.2499, 1.67),
    (19.5229, 0.1578, None),
    (-11.1681, 0.298, 1.67),
    (-16.5667, 0.1557, None),  # 10
    (10.112, 0.4563, 1.55),
    (-1.7208, 0.3271, None),
    (-3.0226, 0.3009, 1.54),
    (1.6395, 0.2919, None),
    (0.0, 0.11, 1.52),  # 15
    (0.0, 0.5447, None),  # 16
]


def build(table, distance=1e10, first=1):
    """first: number of the first row in the lens."""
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
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
radius, thickness, index = ROWS[4]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[6]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[8]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
radius, thickness, index = ROWS[10]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[11][0], 0.0, None)], first=11))
radius, thickness, index = ROWS[12]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[13][0], 0.0, None)], first=13))
print(json.dumps(out))
