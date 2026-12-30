"""Miniature camera lens, 7 elements, 4 mm, f/1.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (0.1389, -0.00011, 0.017892, -0.04495, 0.075512, -0.06908, 0.033996, -0.00709, 0.0, 0.0),
    3: (-99.0, -0.05432, 0.18366, -0.277, 0.25549, -0.14363, 0.044636, -0.00592, 0.0, 0.0),
    4: (7.9633, -0.15816, 0.33063, -0.46726, 0.43502, -0.24033, 0.069169, -0.00804, 0.003764, -0.00211),
    5: (1.7235, -0.12163, 0.18611, -0.18827, 0.074125, 0.13342, -0.17857, 0.080133, 0.0, 0.0),
    6: (-99.0, -0.0928, 0.03459, -0.17848, 0.50201, -0.90718, 0.98824, -0.52899, 0.076411, 0.023655),
    7: (2.5632, -0.12582, -0.042008, 0.21599, -0.88255, 2.0854, -3.0062, 2.6632, -1.3297, 0.28277),
    8: (20.7564, -0.12488, -0.10527, 0.51962, -1.8567, 4.1401, -5.7972, 5.0396, -2.4918, 0.53719),
    9: (23.332, -0.074873, -0.019914, 0.022267, -0.01053, -0.01818, 0.04713, -0.04013, 0.015264, -0.00201),
    10: (-61.0168, 0.019573, -0.03348, -0.00419, 0.025517, -0.03706, 0.027385, -0.01092, 0.002227, -0.00018),
    11: (-1.0745, 0.069441, -0.089088, 0.11654, -0.10718, 0.05948, -0.02061, 0.004595, -0.00062, 3.88e-05),
    12: (-40.1088, -0.046439, -0.058547, 0.068529, -0.04392, 0.014051, -0.00111, -0.00056, 0.000162, -1.3e-05),
    13: (-22.6748, -0.069075, -8.56e-05, 0.004156, 0.001062, -0.00246, 0.001239, -0.0003, 3.7e-05, -1.8e-06),
    14: (-3.3946, -0.053273, 0.033982, -0.01264, 0.004878, -0.00158, 0.000342, -4.5e-05, 3.28e-06, -1e-07),
    15: (-83.3943, -0.038817, 0.020321, -0.00588, 0.0004, 0.000238, -7.9e-05, 1.09e-05, -7.2e-07, 1.85e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.4976, None),  # 1
    (1.6959, 0.6795, 1.55),
    (26.4205, 0.062, None),
    (5.8572, 0.2105, 1.65),
    (2.6319, 0.3984, None),  # 5
    (-79.5554, 0.2803, 1.55),
    (-9.6998, 0.1684, None),
    (-5.234, 0.4406, 1.65),
    (-8.0541, 0.4094, None),
    (-11.5791, 0.67, 1.55),  # 10
    (-1.748, 0.0262, None),
    (4.5289, 0.3654, 1.65),
    (3.3992, 0.5182, None),
    (-1.8369, 0.2, 1.55),
    (7.7208, 0.0934, None),  # 15
    (0.0, 0.11, 1.52),
    (0.0, 0.4042, None),  # 17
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
