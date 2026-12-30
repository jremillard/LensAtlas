"""Miniature camera lens, 7 elements, 4.22 mm, f/1.68. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-2.4815, 0.012073, -0.019351, 0.037343, -0.077892, 0.10588, -0.094942, 0.054139, -0.017068, 0.0022121),
    2: (-7.9537, 0.033235, -0.15417, 0.21092, -0.22566, 0.19521, -0.097115, 0.016777, 0.0054321, -0.0021484),
    3: (-6.6805, 0.085667, -0.16785, 0.2304, -0.32084, 0.38027, -0.28334, 0.12556, -0.031723, 0.0036867),
    4: (-22.6441, -0.052823, 0.0076796, -0.1701, 0.60811, -1.0815, 1.155, -0.74782, 0.26901, -0.041001),
    5: (30.6158, -0.094588, 0.12556, -0.39701, 1.3197, -2.5585, 2.9389, -2.007, 0.75457, -0.12002),
    6: (0.0011, -0.036807, 0.060165, 0.028487, -0.094307, 0.17023, -0.30989, 0.35668, -0.20513, 0.046127),
    7: (0.0, -0.025178, -0.066618, -0.14457, 0.88118, -1.871, 2.1829, -1.4571, 0.53114, -0.083844),
    8: (-7.6507, 0.080704, -0.28658, 0.45709, -0.82027, 1.185, -1.1503, 0.69775, -0.23261, 0.03194),
    9: (42.7934, 0.033781, 0.11343, -0.5764, 1.1086, -1.3088, 0.95615, -0.41143, 0.094836, -0.0090042),
    10: (8.4499, -0.22975, 0.46141, -0.82723, 1.0489, -0.90917, 0.51467, -0.17905, 0.03445, -0.0027938),
    11: (-16.1638, -0.027549, -0.0023671, -0.049872, 0.069358, -0.056886, 0.027503, -0.007782, 0.0012291, -8.455e-05),
    12: (0.0, -0.031045, 0.069656, -0.11833, 0.099107, -0.052983, 0.018356, -0.003852, 0.00043815, -2.0621e-05),
    13: (-0.7884, 0.047411, 0.013926, -0.049251, 0.042511, -0.017313, 0.0039418, -0.00051974, 3.7348e-05, -1.1376e-06),
    14: (0.0, 0.036032, -0.043828, 0.023214, -0.0078324, 0.0017279, -0.00025283, 2.3811e-05, -1.2851e-06, 2.9294e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.8938, 0.3729, 1.54),  # 1
    (1.8737, 0.1225, None),
    (1.7385, 0.6037, 1.55),
    (12.8238, 0.0806, None),
    (9.0451, 0.22, 1.67),  # 5
    (3.3908, 0.377, None),
    (39.4347, 0.3958, 1.55),
    (-9.4964, 0.1877, None),
    (-9.6554, 0.3092, 1.67),
    (14.7571, 0.2518, None),  # 10
    (1.9955, 0.546, 1.55),
    (-8.9168, 0.4304, None),
    (-1.4667, 0.3, 1.54),
    (-66.4438, 0.6393, None),
    (0.0, 0.21, 1.52),  # 15
    (0.0, 0.1027, None),  # 16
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
