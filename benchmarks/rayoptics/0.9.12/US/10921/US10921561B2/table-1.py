"""Camera lens, 7 elements, 4.22 mm, f/1.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-2.3882, 0.025972, -0.0080753, 0.002726, -0.028982, 0.063894, -0.08402, 0.064279, -0.027086, 0.0048515),
    2: (-9.0973, 0.005639, -0.046467, 0.11725, -0.35723, 0.69989, -0.83899, 0.60455, -0.24098, 0.040829),
    3: (-14.2515, 0.033995, -0.068515, 0.032601, 0.057953, -0.17212, 0.26049, -0.21817, 0.094616, -0.016724),
    4: (-65.4469, -0.022098, -0.19298, 0.64919, -1.4119, 2.107, -2.0496, 1.2217, -0.40221, 0.055806),
    5: (-101.2443, 0.04304, -0.23904, 0.69281, -1.4927, 2.2302, -2.1963, 1.3307, -0.44298, 0.061653),
    6: (-0.5897, 0.052024, -0.12516, 0.32868, -0.73821, 1.126, -1.1175, 0.69112, -0.24037, 0.036113),
    7: (0.0, -0.030016, -0.034909, -0.24316, 1.004, -1.8029, 1.8792, -1.1448, 0.37694, -0.052149),
    8: (-8.0448, 0.053739, -0.13483, -0.33676, 1.2208, -1.8034, 1.5333, -0.75202, 0.19575, -0.020912),
    9: (-14.7073, 0.10254, -0.15798, 0.0015362, 0.2067, -0.33454, 0.28807, -0.13945, 0.035541, -0.0037331),
    10: (15.5971, -0.13746, 0.072725, 0.020299, -0.093877, 0.086951, -0.042102, 0.011824, -0.0018452, 0.00012463),
    11: (-7.672, 0.081115, -0.17867, 0.144, -0.077858, 0.030502, -0.0089876, 0.0018222, -0.00021241, 1.0379e-05),
    12: (0.0, 0.10374, -0.17007, 0.089959, -0.019136, -0.0019298, 0.0019738, -0.00044224, 4.4872e-05, -1.7808e-06),
    13: (-0.7902, 0.18414, -0.35799, 0.2928, -0.12737, 0.03365, -0.0056081, 0.00057864, -3.3839e-05, 8.5856e-07),
    14: (0.0, 0.16736, -0.26622, 0.17253, -0.062432, 0.013886, -0.0019483, 0.00016809, -8.1187e-06, 1.6723e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.8966, 0.4409, 1.54),  # 1
    (2.8227, 0.2279, None),
    (2.7605, 0.5365, 1.55),
    (-9.2694, 0.0367, None),
    (-497.8584, 0.22, 1.67),  # 5
    (3.6857, 0.4286, None),
    (-107.667, 0.2512, 1.67),
    (-148.5791, 0.1319, None),
    (-40.9435, 0.4024, 1.67),
    (8.8726, 0.1998, None),  # 10
    (1.5837, 0.4615, 1.55),
    (5.4538, 0.9597, None),
    (-1.5902, 0.3, 1.54),
    (-8.4982, 0.2289, None),
    (0.0, 0.2081, 1.52),  # 15
    (0.0, 0.113, None),  # 16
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
