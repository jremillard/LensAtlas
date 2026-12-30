"""Wide-angle lens, 9 elements, 5.2 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-6.1912, 0.012611, -0.0039055, 0.0012297, -0.0013142, 0.00059748, -0.00015043),
    2: (-69.6663, -0.0011893, -0.0087354, 0.011961, -0.0087938, 0.0032953, -0.00056221),
    3: (-7.0786, 0.0024279, -0.01031, 0.016265, -0.011572, 0.0051221, -0.00089086),
    4: (11.1709, 0.0015129, -0.018435, 0.016399, -0.011742, 0.0061326, -0.0011483),
    5: (-15.4735, -0.022567, 0.00073569, -0.0069427, 0.006623, -0.001607, 4.9718e-05),
    6: (-6.5658, -0.017069, 0.0090136, -0.0089558, 0.0073667, -0.0025244, 0.00029462),
    7: (-5.4776, -0.0066468, 0.003471, -0.0022722, 0.00091913, -0.00020707, 1.764e-05),
    8: (-80.7985, -0.014252, 0.0017386, -0.00017978, -0.00044014, 0.00016841, -2.3302e-05),
    9: (-25.0105, -0.014312, -0.0033593, 0.0037745, -0.0019008, 0.00039631, -3.0191e-05),
    10: (83.2607, -0.037385, 0.015622, -0.0079414, 0.0019925, -0.00027835, 1.9124e-05),
    11: (-1.6409, 0.030568, -0.0086513, -0.00059322, 0.00066975, -0.0001102, 5.7504e-06),
    12: (-3.9691, 0.021108, -0.015113, 0.0054603, -0.0011172, 0.00012378, -5.4586e-06),
    13: (-0.6747, -0.023637, 0.0012677, 0.00014263, -7.7032e-05, 7.1356e-06, -2.805e-07),
    14: (-89.519, 0.013034, -0.0086498, 0.0021037, -0.00031565, 2.6029e-05, -8.7988e-07),
    15: (0.9818, -0.0041483, -6.6013e-05, 0.00017826, -3.2203e-05, 2.5348e-06, -7.1466e-08),
    16: (-5.9809, 0.0017453, -0.0015419, 0.00095872, -0.00018589, 1.4425e-05, -3.9875e-07),
    17: (53.9324, -0.031969, -0.0023487, 0.0015517, -0.00022149, 1.4806e-05, -3.9361e-07),
    18: (-5.309, -0.019696, 0.0026632, -0.00021961, 1.0832e-05, -3.0416e-07, 3.5838e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.5377, 0.3835, 1.54),  # 1
    (9.3629, 0.1, None),
    (6.9821, 0.2452, 1.54),
    (8.4969, 0.1469, None),
    (5.8262, 0.2, 1.64),  # 5
    (4.1044, 0.3631, None),
    (8.8934, 0.6342, 1.54),
    (17.5904, 0.3098, None),
    (8.7106, 0.6808, 1.54),
    (-25.6614, 0.1256, None),  # 10
    (-3.2463, 0.2, 1.64),
    (-6.7272, 0.2396, None),
    (2.9956, 0.621, 1.54),
    (12.1087, 0.6121, None),
    (-6.8459, 0.3764, 1.54),  # 15
    (-2.4887, 0.7364, None),
    (-28.3157, 0.4, 1.54),
    (1.9359, 0.4753, None),
    (0.0, 0.2, 1.52),
    (0.0, 0.3, None),  # 20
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
