"""Miniature camera lens, 8 elements, 6.52 mm, f/1.69. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.32  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, 0.00057196, -9.3337e-05, 0.00019045, -0.00010983, 3.6851e-05, -7.7153e-06, 9.8775e-07, -8.8714e-08, 0.0),
    2: (0.0, -0.0076427, 0.0032533, -0.00072044, 3.9117e-05, 9.842e-06, -1.252e-06, 0.0, 0.0, 0.0),
    3: (0.0, -0.022157, 0.0068755, 0.00075993, -0.0017372, 0.00078686, -0.00016937, 1.5176e-05, 0.0, 0.0),
    4: (0.0, -0.015503, 0.0082168, -0.0048834, 0.0041847, -0.0023294, 0.00064452, -5.4024e-05, -4.1803e-06, 0.0),
    5: (-33.465, 0.0016169, -0.0043575, 0.0067422, -0.0092489, 0.0086676, -0.0049442, 0.001703, -0.00031584, 2.3999e-05),
    6: (0.0, -0.0054709, -0.00069406, -0.0079884, 0.014888, -0.014813, 0.0089509, -0.0031962, 0.00062739, -5.2109e-05),
    7: (0.0, -0.0067314, -0.010382, 0.0083065, -0.011373, 0.010049, -0.0059337, 0.0022014, -0.00046244, 4.1454e-05),
    8: (0.0, 0.019573, -0.080853, 0.094993, -0.081562, 0.048195, -0.018861, 0.0046325, -0.00064592, 3.9175e-05),
    9: (0.0, 0.0094928, -0.088449, 0.096124, -0.073292, 0.039748, -0.01434, 0.0031927, -0.00038999, 1.9694e-05),
    10: (0.0, -0.0063521, -0.02983, 0.024959, -0.013805, 0.005571, -0.0015577, 0.00027604, -2.7187e-05, 1.1187e-06),
    11: (0.0, -0.0089131, 0.0049917, -0.0036984, 0.0015116, -0.00044348, 8.9741e-05, -1.1751e-05, 8.8329e-07, -2.833e-08),
    12: (0.0, -0.043034, 0.015319, -0.0041573, 0.00081606, -0.00011727, 1.2536e-05, -9.1214e-07, 3.7609e-08, -6.2098e-10),
    13: (-11.2031, 0.010549, -0.0095332, 0.0026098, -0.00070883, 0.00014333, -1.8917e-05, 1.5342e-06, -6.8393e-08, 1.2697e-09),
    14: (0.0, 0.02748, -0.0096987, 0.0010754, -3.757e-06, -1.5339e-05, 2.219e-06, -1.5341e-07, 5.3597e-09, -7.532e-11),
    15: (-2.4005, -0.0084575, 0.00070667, 0.00018152, -3.2847e-05, 2.4209e-06, -9.8897e-08, 2.3406e-09, -3.0149e-11, 1.6438e-13),
    16: (0.0, -0.021991, 0.0035198, -0.00049095, 4.9544e-05, -3.3773e-06, 1.4707e-07, -3.872e-09, 5.5892e-11, -3.3896e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.8568, 0.9224, 1.55),  # 1
    (10.9935, 0.1681, None),
    (5.4492, 0.25, 1.68),
    (3.7, 0.2649, None),
    (10.2087, 0.3381, 1.55),  # 5
    (14.2949, 0.2676, None),
    (-34.0564, 0.58, 1.57),
    (-8.651, 0.094, None),
    (-16.7926, 0.3428, 1.68),
    (508.2367, 0.5953, None),  # 10
    (72.4274, 0.4945, 1.57),
    (498.4285, 0.4596, None),
    (3.4217, 0.695, 1.55),
    (38.9572, 0.9162, None),
    (-3.6161, 0.5843, 1.54),  # 15
    (6.2331, 0.1871, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.643, None),  # 18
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
