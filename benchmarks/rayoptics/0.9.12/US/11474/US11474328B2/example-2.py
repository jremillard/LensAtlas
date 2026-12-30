"""Miniature camera lens, 6 elements, 3.9 mm, f/1.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-0.77801, 0.027461, 0.040041, -0.092218, 0.18543, -0.22203, 0.15065, -0.047837),
    3: (55.237, -0.15041, 0.32778, -0.41514, 0.30034, -0.22813, 0.19436, -0.080143),
    4: (76.781, -0.18769, 0.60178, -1.3779, 2.4802, -3.152, 2.3405, -0.72989),
    5: (-25.405, 0.049951, 0.20639, -0.74344, 1.6095, -2.1271, 1.5138, -0.40677),
    6: (60.784, -0.19346, 0.57273, -2.8298, 6.991, -10.36, 8.1242, -2.5095),
    7: (89.387, -0.30134, 0.88154, -2.5067, 4.3373, -4.6102, 2.7521, -0.65865),
    8: (-31.525, -0.49625, 1.0511, -1.7493, 1.9817, -1.3227, 0.46788, -0.067675),
    9: (-96.809, -0.24195, 0.13613, 0.0067663, -0.23093, 0.30802, -0.15843, 0.028744),
    10: (-24.236, -0.1399, 0.10477, -0.051634, -0.071285, 0.086309, -0.036846, 0.0060111),
    11: (-8.1771, -0.17455, 0.25268, -0.17107, 0.048264, -0.0013772, -0.0016594, 0.00020354),
    12: (-0.68126, 0.099805, -0.065556, 0.0365, -0.0096552, 0.0013216, -8.8157e-05, 2.2302e-06),
    13: (-92.373, -0.022676, -0.007728, 0.0047919, -0.0013134, 0.00016836, -6.1768e-06, -2.2399e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.42, None),  # 1
    (1.467, 0.695, 1.54),
    (9.431, 0.037, None),
    (9.009, 0.22, 1.66),
    (3.199, 0.343, None),  # 5
    (-37.355, 0.221, 1.66),
    (25.95, 0.138, None),
    (6.983, 0.371, 1.54),
    (3.697, 0.243, None),
    (7.729, 0.528, 1.54),  # 10
    (-1.482, 0.556, None),
    (-1.46, 0.298, 1.54),
    (7.58, 0.308, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.413, None),  # 15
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
