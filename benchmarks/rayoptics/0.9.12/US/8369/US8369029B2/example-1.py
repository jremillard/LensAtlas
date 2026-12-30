"""Miniature camera lens, 5 elements, 4.29 mm, f/2.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.21  # no value depends on it

POSITIONS = {  # d3
    1: (0.203,),
    2: (0.282,),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-13.2208, 0.173171, -0.219962, 0.231412, -0.231084, 0.190139, -0.10242),
    3: (-43.5934, -0.0417399, 0.0615343, -0.295688, 0.401471, -0.122296, -0.12386),
    4: (-90.0, 0.037504, -0.0953714, 0.267697, -0.86604, 1.38914, -0.814948),
    5: (15.7374, 0.0558356, -0.0710038, 0.106098, -0.315992, 0.392369, -0.166284),
    7: (-90.0, -0.089223, -0.115769, 0.37466, -0.467083, 0.222744, 0.0),
    8: (-90.0, -0.0803935, -0.0963703, 0.141869, -0.0578265, 0.0200041, 0.0),
    9: (2.74954, 0.0479701, 0.0549222, -0.211643, 0.30931, -0.170177, 0.0334514),
    10: (-3.41243, -0.0685281, 0.129451, -0.114726, 0.0666127, -0.0178138, 0.0013079),
    11: (-61.8834, -0.0215242, -0.0274337, 0.0124934, -0.000770927, -0.000215167, 1.96793e-05),
    12: (-10.271, -0.0610341, 0.0157564, -0.00548171, 0.00142234, -0.000224585, 1.54051e-05),
}  # fmt: skip


def rows(d3):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (0.0, -0.1, None),  # 1
        (2.03676, 0.88, 1.544),
        (-6.23074, d3, None),
        (-7.757784, 0.424, 1.634),
        (4.827075, 0.16, None),  # 5
        (0.0, 0.128, None),
        (-100.0, 0.317, 1.634),
        (-20.302263, 0.197, None),
        (-2.646432, 0.637, 1.544),
        (-0.944067, 0.374, None),  # 10
        (-4.355796, 0.34, 1.53),
        (1.494423, 0.8, None),
        (0.0, 0.2, 1.516),
        (0.0, 0.443, None),  # 14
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
