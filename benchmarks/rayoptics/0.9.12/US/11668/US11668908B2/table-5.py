"""Miniature camera lens, 6 elements, 5.41 mm, f/1.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-2.4733, 0.037171, -0.00065, -0.00156, 0.004397, -0.00513, 0.003816, -0.00181, 0.000493, -6.1e-05),
    2: (0.4204, -0.02479, 0.020538, -0.0064, -0.01044, 0.021049, -0.01894, 0.009477, -0.00251, 0.000269),
    3: (-10.7626, -0.0343, 0.035806, -0.01255, -0.00774, 0.022409, -0.02285, 0.013028, -0.00395, 0.00049),
    4: (-6.632, -0.00324, 0.029771, -0.01986, 0.009812, 0.031678, -0.08074, 0.08627, -0.04495, 0.009529),
    5: (27.7269, -0.04906, -0.05073, 0.24192, -0.72372, 1.2969, -1.4451, 0.9772, -0.36722, 0.059066),
    6: (-95.5786, -0.08388, 0.026311, -0.02141, 0.022662, -0.03931, 0.040326, -0.02345, 0.007551, -0.00103),
    7: (50.0, -0.11989, 0.048388, -0.02458, 0.038011, -0.05706, 0.045412, -0.02142, 0.006019, -0.00077),
    8: (-99.0, -0.09839, 0.029387, -0.0021, 0.001852, -0.0063, 0.004632, -0.00172, 0.000377, -3.8e-05),
    9: (-98.862, -0.02009, -0.02541, 0.019538, -0.01454, 0.008934, -0.00361, 0.000855, -0.00011, 5.32e-06),
    10: (-4.1975, 0.004721, -0.02033, 0.007975, -0.00248, 0.00096, -0.00026, 3.66e-05, -2.6e-06, 6.67e-08),
    11: (0.015, -0.07315, 0.019571, -0.00065, 0.00045, 9.13e-05, -8.6e-06, 4.45e-07, -1.2e-08, 1.43e-10),
    12: (-15.5254, -0.03953, 0.009358, -0.00139, 0.000141, -1.3e-05, 1.15e-06, -7.9e-08, 3.2e-09, -5.4e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.0397, 0.8608, 1.55),  # 1
    (11.392, 0.1112, None),
    (10.4558, 0.4054, 1.68),
    (4.1216, 0.4195, None),
    (-64.9102, 0.3914, 1.55),  # 5
    (-53.5324, 0.1966, None),
    (179.9392, 0.3506, 1.67),
    (67.4189, 0.5624, None),
    (13.9289, 0.6141, 1.55),
    (-4.2025, 1.0153, None),  # 10
    (-4.9556, 0.4798, 1.54),
    (3.2525, 0.4676, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.1352, None),  # 14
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
