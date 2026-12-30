"""Miniature camera lens, 6 elements, 4.51 mm, f/2.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-1.5057, 0.031794, 0.03843, -0.11667, 0.19111, -0.1812, 0.088366, -0.020393),
    2: (-10.0347, -0.13244, -0.13141, 0.84616, -1.4606, 1.2455, -0.54402, 0.095591),
    3: (-10.024, -0.15457, -0.10409, 1.0589, -1.9127, 1.6802, -0.72659, 0.121),
    4: (-1.0, -0.043233, 0.057574, 0.07028, 0.15539, -0.66806, 0.74842, -0.27071),
    5: (-10.0275, -0.066965, -0.0064048, -0.25863, 0.7646, -1.0981, 0.80744, -0.2235),
    6: (-10.0287, -0.05836, 0.12433, -0.53344, 0.80871, -0.6758, 0.32202, -0.062472),
    7: (-5.6796, -0.12268, 0.45063, -0.97645, 1.016, -0.53035, 0.13711, -0.015051),
    8: (-7.4813, -0.1018, 0.22883, -0.4022, 0.37282, -0.17368, 0.039575, -0.0035454),
    9: (-33.283, 0.094397, -0.1804, 0.10599, -0.033285, 0.0037876, 0.00040503, -8.9297e-05),
    10: (-10.0312, 0.097271, -0.15293, 0.088329, -0.031456, 0.0066922, -0.00077307, 3.7673e-05),
    11: (-3.1763, -0.11928, -0.011183, 0.015941, -0.0037453, 0.00041491, -2.2877e-05, 5.0628e-07),
    12: (-2.6068, -0.1355, 0.042917, -0.011355, 0.0022629, -0.00028786, 1.9679e-05, -5.3412e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.7069, 0.6621, 1.55),  # 1
    (5.9584, 0.0464, None),
    (6.4618, 0.2378, 1.65),
    (3.8904, 0.4277, None),
    (32.367, 0.3799, 1.55),  # 5
    (-9.5473, 0.3498, None),
    (-1.3875, 0.3625, 1.65),
    (-1.9348, 0.0524, None),
    (3.1571, 0.5, 1.55),
    (35.3741, 0.7153, None),  # 10
    (5.6136, 0.4023, 1.55),
    (1.8202, 0.5954, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.3284, None),  # 14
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
