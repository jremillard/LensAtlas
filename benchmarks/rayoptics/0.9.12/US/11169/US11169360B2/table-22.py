"""Miniature camera lens, 7 elements, 4.02 mm, f/1.87. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.486, -0.01762, 0.027191, -0.099288, 0.16264, -0.16476, 0.098961, -0.034571, 0.0065346, -0.00051777),
    2: (-0.4933, -0.013261, 0.068977, -0.24865, 0.51443, -0.63678, 0.47537, -0.20995, 0.050433, -0.0050647),
    3: (-0.2473, 0.0019877, 0.011964, -0.12469, 0.32933, -0.441, 0.35009, -0.16576, 0.043105, -0.0047301),
    4: (0.1883, 0.033235, -0.23664, 0.68995, -1.1883, 0.9729, 0.1053, -0.82863, 0.57377, -0.12976),
    5: (0.5286, 0.062458, -0.39231, 1.7796, -4.5885, 7.2641, -7.0353, 4.0442, -1.2555, 0.15812),
    6: (95.77, -0.1431, 0.57902, -2.5793, 8.5694, -18.476, 25.189, -20.916, 9.5757, -1.8348),
    8: (-24.8214, 0.070629, -0.56582, 3.5191, -12.742, 28.952, -41.286, 35.535, -16.752, 3.2627),
    9: (-4.2782, -0.047559, 0.085584, -0.26545, 1.2293, -3.0719, 4.3413, -3.5117, 1.483, -0.2535),
    10: (8.2946, -0.0064389, -0.16981, 0.58745, -1.5775, 2.7165, -3.1385, 2.3259, -1.0191, 0.20011),
    11: (-99.0, 0.0351, -0.093674, 0.13566, -0.14809, 0.073876, 0.009017, -0.036586, 0.018576, -0.0027809),
    12: (5.9523, 0.074503, -0.26636, 0.64741, -1.307, 1.7364, -1.4817, 0.81856, -0.26709, 0.03862),
    13: (1.0047, 0.12464, -0.147, 0.18122, -0.22332, 0.18124, -0.082442, 0.020567, -0.0025952, 0.00011958),
    14: (-1.7611, -0.058137, 0.10569, -0.10091, 0.055989, -0.018309, 0.003573, -0.00040097, 2.2679e-05, -4.2692e-07),
    15: (-99.0, -0.075646, 0.061669, -0.041405, 0.017457, -0.0045437, 0.00067991, -4.5035e-05, -8.4271e-07, 2.0364e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.7817, 0.4319, 1.55),  # 1
    (2.7922, 0.0633, None),
    (2.7899, 0.25, 1.67),
    (1.6438, 0.098, None),
    (1.883, 0.7236, 1.55),  # 5
    (14.0609, 0.0767, None),
    (0.0, 0.05, None),
    (2.6328, 0.2816, 1.67),
    (2.6822, 0.265, None),
    (5.9501, 0.2779, 1.54),  # 10
    (45.4736, 0.394, None),
    (-3.426, 0.3373, 1.64),
    (-2.4134, 0.5106, None),
    (-3.2646, 0.25, 1.54),
    (4.4225, 0.6899, None),  # 15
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
