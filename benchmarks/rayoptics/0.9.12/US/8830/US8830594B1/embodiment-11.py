"""Miniature camera lens, 6 elements, 3.33 mm, f/2.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (0.95391, -0.010613, -0.083456, 0.41238, -1.2333, 1.6831, -0.9606, 0.0),
    3: (10.0, -0.10318, 0.0095682, -0.051426, -0.19554, 0.29784, -0.28253, 0.0),
    4: (-1.7234, -0.21422, -0.43294, 1.576, -3.6642, 4.1735, -2.1217, 0.0),
    5: (-5.1323, -0.076902, -0.21791, 0.43632, -0.52062, 0.3067, -0.1109, 0.0),
    6: (-50.0, -0.052376, 0.13397, -0.54119, 0.73861, -0.55305, 0.16841, 0.0),
    7: (-2.8063, -0.12925, 0.053618, 0.05229, -0.18959, 0.10953, -0.0016108, 0.0),
    8: (-1.6325, 0.14911, -0.19551, 0.43287, -0.45119, 0.26005, -0.070026, 0.0),
    9: (-1.1537, -0.060414, 0.13872, -0.11935, 0.11037, -0.05022, 0.0079383, 0.0),
    10: (-6.4469, 0.080293, -0.13758, 0.061659, -0.012164, -0.0018323, 0.0015013, -0.00021127),
    11: (-9.5202, 0.18226, -0.22839, 0.11753, -0.036051, 0.0065466, -0.00059415, 1.7024e-05),
    12: (-4.0531, -0.18829, 0.067981, -0.010849, 0.0008459, -3.6197e-05, 2.7309e-06, -1.9451e-07),
    13: (-3.4238, -0.13061, 0.05505, -0.014859, 0.0024766, -0.00025796, 1.5388e-05, -4.0562e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.16, None),  # 1
    (1.871, 0.448, 1.535),
    (5.418, 0.213, None),
    (2.677, 0.245, 1.634),
    (1.982, 0.235, None),  # 5
    (-64.388, 0.55, 1.53),
    (-1.516, 0.229, None),
    (-0.73, 0.394, 1.583),
    (-1.504, 0.057, None),
    (2.21, 0.409, 1.544),  # 10
    (5.257, 0.071, None),
    (1.198, 0.566, 1.535),
    (1.052, 0.8, None),
    (0.0, 0.175, 1.517),
    (0.0, 0.362, None),  # 15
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
