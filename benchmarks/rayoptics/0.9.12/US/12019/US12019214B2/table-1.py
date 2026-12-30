"""Miniature camera lens, 8 elements, 9 mm, f/1.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.45  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.12086, 0.0011593, 0.00097283, 0.00045026, -0.0010841, 0.00065748, -0.00020337, 3.4768e-05, -3.1172e-06, 1.1386e-07),
    2: (2.8533, -0.068101, 0.084704, -0.055922, 0.020524, -0.0036117, -7.8703e-05, 0.00015399, -2.5096e-05, 1.3456e-06),
    3: (-9.994, -0.016519, -0.018343, 0.045549, -0.037554, 0.01723, -0.0048187, 0.00081917, -7.7849e-05, 3.1661e-06),
    4: (-7.3056, 0.09488, -0.15629, 0.10176, -0.019923, -0.0093273, 0.006496, -0.0016147, 0.00018994, -8.8008e-06),
    5: (2.7231, 0.076779, -0.09894, 0.027784, 0.031499, -0.031039, 0.012207, -0.0025328, 0.0002729, -1.2055e-05),
    6: (8.7796, 0.0082664, -0.016458, 0.016415, -0.0052536, -0.0010392, 0.0011854, -0.00033235, 4.1066e-05, -1.9185e-06),
    7: (-20.746, -0.016326, -0.011757, 0.021971, -0.011199, 0.0013475, 0.0007194, -0.00030384, 4.5042e-05, -2.4272e-06),
    8: (-13.581, -0.029663, 0.0050123, 0.0084511, -0.0061042, 0.0010697, 0.00028857, -0.00015557, 2.5277e-05, -1.4661e-06),
    9: (-20.038, -0.029654, 0.0070306, 0.006053, -0.0058122, 0.0023036, -0.00055316, 7.8349e-05, -5.2311e-06, 0.0),
    10: (-3.1437, -0.02921, 0.0046058, 0.007271, -0.0070093, 0.0033953, -0.0011291, 0.00025178, -3.344e-05, 1.9616e-06),
    11: (8.2105, -0.0041289, -0.011792, 0.002004, 0.0031176, -0.003766, 0.0019185, -0.00055209, 8.4812e-05, -5.2296e-06),
    12: (-6.8897, -0.0017775, -0.012024, 0.006489, -0.0021223, 0.00021651, 8.4148e-05, -3.8258e-05, 6.5855e-06, -4.1844e-07),
    13: (-5.1327, -0.062486, -0.0026149, 0.0091246, -0.0061863, 0.0027918, -0.00084945, 0.00016304, -1.781e-05, 8.4571e-07),
    14: (-8.3693, -0.050491, 0.0049865, 0.0015984, -0.0011989, 0.00039907, -7.7218e-05, 8.672e-06, -5.2331e-07, 1.3267e-08),
    15: (-0.28135, -0.020511, 0.0039654, -0.0010332, 0.00023578, -1.5251e-05, -3.0704e-06, 6.0102e-07, -3.8255e-08, 8.592e-10),
    16: (-30.0, -0.0275, 0.0047835, -0.00096947, 0.00019577, -2.4993e-05, 1.4715e-06, 6.4911e-09, -5.1869e-09, 1.8769e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.206, 0.855, 1.5444),  # 1
    (4.778, 0.052, None),
    (2.761, 0.3, 1.68),
    (2.336, 0.114, None),
    (4.511, 1.144, 1.5444),  # 5
    (24.831, 0.164, None),
    (4.984, 0.322, 1.68),
    (5.084, 0.841, None),
    (24.491, 0.38, 1.68),
    (12.736, 0.752, None),  # 10
    (-19.83, 0.5, 1.68),
    (-10.294, 0.369, None),
    (8.035, 0.507, 1.5444),
    (4.554, 1.332, None),
    (-6.262, 0.507, 1.5444),  # 15
    (-54.159, 0.4, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.39, None),  # 18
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
