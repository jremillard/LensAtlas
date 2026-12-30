"""Miniature camera lens, 6 elements, 3.63 mm, f/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-20.0, -0.068266, -0.041041, 0.007153, -0.0038933, -0.043374, 0.023079),
    3: (-4.6527, -0.10173, -0.010998, 0.012422, -0.011494, -0.0032138, 0.0015164),
    4: (-19.765, -0.0211, -0.0032657, 0.013146, -0.012842, 0.0057218, -0.00088417),
    5: (-7.4571, 0.0084845, -0.0094073, 0.0070189, -0.0045206, 0.0016894, -0.00023893),
    6: (2.9861, -0.025447, 0.0070844, 0.01169, -0.0044677, 0.00047949, 0.0),
    7: (-20.0, -0.034044, -0.0078072, 0.0032627, -0.0011558, 0.00027053, 0.0),
    8: (-5.0792, 0.011994, -0.0038728, -0.0079953, 0.0042012, -0.0010207, 0.00010469),
    9: (-2.0592, 0.025636, -0.0053218, 7.8239e-05, 0.00012443, 2.1946e-05, 0.0),
    10: (-14.462, 0.011672, -0.00054624, -7.6832e-05, 1.0677e-05, -1.5955e-06, 0.0),
    11: (-95.53, -0.0013041, 0.0090596, -0.0044066, 0.00095925, -0.00010114, 4.1642e-06),
    12: (-1.0, -0.087064, 0.0047625, 0.00058995, -6.4917e-05, -2.16e-06, 3.1951e-07),
    13: (-1.9442, -0.046232, 0.0064473, -0.00049717, 1.7588e-05, -2.0467e-07, -4.9869e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.123, None),  # 1
    (-57.637, 0.777, 1.53),
    (-1.702, 0.1, None),
    (3.457, 0.273, 1.65),
    (1.839, 0.533, None),  # 5
    (-10.02, 0.6, 1.53),
    (10.034, 0.271, None),
    (15.894, 0.914, 1.53),
    (-1.469, 0.12, None),
    (-2.36, 0.35, 1.639),  # 10
    (-3.906, 0.1, None),
    (1.363, 0.518, 1.535),
    (0.934, 1.0, None),
    (0.0, 0.32, 1.517),
    (0.0, 0.218, None),  # 15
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
