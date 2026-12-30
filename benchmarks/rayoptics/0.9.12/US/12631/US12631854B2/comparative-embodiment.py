"""Miniature camera lens, 7 elements, 5.577 mm, f/1.68. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.28  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-1.0822, 0.011106, 0.013243, -0.012064, 0.014837, -0.016153, 0.011577, -0.0047811, 0.0010414, -9.4636e-05),
    2: (-309.35, 0.041487, -0.045704, 0.088457, -0.14352, 0.15075, -0.097307, 0.037288, -0.0077759, 0.00067749),
    3: (1035.8, 0.032034, -0.024985, 0.032163, -0.023993, 0.0090345, 0.00072054, -0.0022067, 0.00091548, -0.00013353),
    4: (30.653, 0.001907, 0.013664, 0.0061337, -0.041586, 0.062639, -0.052003, 0.025422, -0.0064456, 0.00061025),
    5: (-495.37, -0.044156, 0.030745, -0.1303, 0.30736, -0.45187, 0.40282, -0.21202, 0.060752, -0.0072408),
    6: (-395.26, -0.032462, 0.014, -0.067049, 0.11796, -0.12243, 0.075123, -0.025616, 0.0043913, -0.00026875),
    7: (873.24, -0.060041, 0.065011, -0.1629, 0.25268, -0.24464, 0.14287, -0.048242, 0.0085895, -0.00061574),
    8: (733.58, -0.064178, 0.060494, -0.11952, 0.14375, -0.10585, 0.047244, -0.012272, 0.0016863, -9.393e-05),
    9: (-17.585, -0.046267, 0.025794, -0.011395, -0.0020528, 0.0039047, -0.0017811, 0.00041269, -4.8156e-05, 2.2283e-06),
    10: (-13.387, -0.12019, 0.081235, -0.043519, 0.016543, -0.0048908, 0.0010732, -0.0001505, 1.1519e-05, -3.6054e-07),
    11: (-2.063, -0.035785, -0.0086057, -0.0022031, 0.00084517, 0.00012975, -6.6497e-05, 8.8827e-06, -5.2514e-07, 1.1933e-08),
    12: (-6.1623, 0.068446, -0.068809, 0.0234, -0.0049165, 0.0007313, -7.7094e-05, 5.3508e-06, -2.1443e-07, 3.7095e-09),
    13: (-3.0646, -0.040472, 0.018688, -0.0043856, 0.00076957, -0.0001005, 8.9927e-06, -5.0893e-07, 1.6284e-08, -2.2376e-10),
    14: (-800.74, -0.033198, 0.014946, -0.0051466, 0.0011363, -0.00015932, 1.4091e-05, -7.5803e-07, 2.257e-08, -2.8458e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.95, 0.982, 1.4959),  # 1
    (9.049, 0.118, None),
    (49.411, 0.409, 1.67),
    (7.366, 0.364, None),
    (17.637, 0.238, 2.1552),  # 5
    (16.497, 0.3, None),
    (-321.588, 0.331, 1.4959),
    (483.225, 0.411, None),
    (7.829, 0.336, 1.5584),
    (10.473, 0.293, None),  # 10
    (1.839, 0.285, 1.5168),
    (3.007, 1.091, None),
    (-2.129, 0.35, 1.5168),
    (-3205.812, 0.248, None),
    (0.0, 0.21, 1.5168),  # 15
    (0.0, 0.212, None),  # 16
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
