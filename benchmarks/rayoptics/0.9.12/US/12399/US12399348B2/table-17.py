"""Miniature camera lens, 5 elements, 3.19 mm, f/2.24. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-2.5667, 0.068084, 0.071022, -0.94396, 6.7687, -31.966, 98.158, -188.09, 202.62, -93.404),
    2: (-15.9416, -0.033759, 0.0077038, -0.99214, 6.1301, -25.509, 63.793, -95.216, 76.771, -25.68),
    3: (99.0, -0.20093, 0.21389, -0.55945, -4.4035, 30.133, -92.043, 155.24, -141.62, 54.495),
    4: (-63.1108, -0.23938, 0.7867, -2.1157, 3.259, -2.1523, -1.7367, 4.793, -3.8038, 1.1035),
    5: (-0.6643, -0.33306, 0.7714, -1.7405, 3.5792, -6.0506, 7.3737, -5.8742, 2.7262, -0.5603),
    6: (-99.0, -0.16684, 0.10001, -0.14939, 0.42064, -1.0113, 1.5348, -1.4263, 0.74535, -0.16197),
    7: (2.7092, -0.047382, -0.10232, 0.18203, -0.24939, 0.044051, 0.32655, -0.41048, 0.20207, -0.036626),
    8: (-4.3735, -0.30917, 0.60939, -1.2672, 1.8948, -1.9447, 1.3064, -0.53185, 0.11771, -0.010852),
    9: (12.4168, -0.12445, 0.0090584, 0.043006, -0.033466, 0.01314, -0.0030356, 0.00041396, -3.0815e-05, 9.6487e-07),
    10: (-5.0126, -0.095126, 0.049955, -0.020693, 0.0060659, -0.001269, 0.00018356, -1.7554e-05, 1.0277e-06, -2.8615e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.6826, 0.546, 1.55),  # 1
    (5.4064, 0.2698, None),
    (-13.6268, 0.2249, 1.67),
    (5.2019, 0.1, None),
    (3.6991, 0.3256, 1.55),  # 5
    (93.9505, 0.5036, None),
    (-4.5769, 0.6757, 1.55),
    (-0.6713, 0.1, None),
    (10.7535, 0.387, 1.54),
    (0.6205, 0.5193, None),  # 10
    (0.0, 0.2276, 1.52),
    (0.0, 0.5206, None),  # 12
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
