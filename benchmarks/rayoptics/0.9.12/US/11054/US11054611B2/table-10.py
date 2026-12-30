"""Miniature camera lens, 6 elements, 3.94 mm, f/1.78. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.0417, 0.0020962, -0.017919, 0.15641, -0.54777, 1.088, -1.3015, 0.92785, -0.36364, 0.059993),
    2: (1.488, -0.079553, 0.35465, -0.6286, -0.01981, 2.4761, -5.3486, 5.5349, -2.9232, 0.63239),
    4: (4.2669, -0.13901, 0.41727, -0.44612, -1.4795, 7.3543, -14.549, 15.622, -8.8892, 2.1103),
    5: (-1.011, -0.055602, 0.022282, 1.3017, -8.9688, 32.836, -72.248, 95.471, -69.856, 21.869),
    6: (99.0, -0.089891, 0.047988, -0.50376, 1.3651, -1.7307, -1.5066, 7.9741, -9.9008, 4.415),
    7: (64.6231, -0.1107, -0.19065, 1.3556, -5.7192, 13.885, -21.189, 20.037, -10.677, 2.452),
    8: (-73.6342, -0.24266, 0.19768, -0.53676, 1.6307, -3.6415, 4.6453, -3.1412, 1.036, -0.13006),
    9: (99.0, -0.23429, 0.20643, -0.46354, 1.1481, -1.8883, 1.8713, -1.0646, 0.3208, -0.039797),
    10: (-27.5361, -0.072507, 0.042411, -0.35487, 0.88708, -1.1552, 0.88638, -0.40888, 0.10477, -0.011367),
    11: (-7.1845, -0.12751, 0.21577, -0.43789, 0.57013, -0.4217, 0.18298, -0.046515, 0.006437, -0.00037543),
    12: (-2.9739, -0.16996, 0.03309, 0.057797, -0.0399, 0.012326, -0.002185, 0.00022923, -1.3242e-05, 3.2348e-07),
    13: (-11.1816, -0.15053, 0.10815, -0.059459, 0.023049, -0.0062865, 0.001168, -0.00014066, 9.9512e-06, -3.1378e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.5696, 0.7838, 1.55),  # 1
    (18.0567, 0.0965, None),
    (0.0, -0.0686, None),
    (5.5386, 0.2, 1.67),
    (2.5101, 0.3185, None),  # 5
    (-2152.3402, 0.3956, 1.55),
    (-17.8234, 0.1864, None),
    (-19.634, 0.3, 1.67),
    (107.0512, 0.2807, None),
    (30.2144, 0.661, 1.55),  # 10
    (-1.2638, 0.2338, None),
    (-2.9254, 0.3245, 1.54),
    (1.477, 0.2401, None),
    (0.0, 0.1101, 1.52),
    (0.0, 0.6277, None),  # 15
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
