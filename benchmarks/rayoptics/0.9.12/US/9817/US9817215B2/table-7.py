"""Miniature camera lens, 6 elements, 2.08 mm, f/2.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.1  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (16.6, 0.145, -0.0785, 0.0366, -0.0107, -0.00244, 0.000693),
    2: (-243.0, 0.164, -0.138, -0.00479, 0.0993, -0.107, 0.0392),
    3: (0.624, -0.0768, -0.773, 1.12, -0.805, 0.845, 0.135),
    4: (5.14, -0.369, -0.975, 1.75, -2.36, -3.42, -0.851),
    6: (39.6, -0.0659, 0.0228, -1.2, 4.22, -0.114, 2.08e-08),
    7: (1.43, 0.0066, -0.482, -0.0675, 1.47, -1.7, 1.74),
    8: (5.66, 0.055, -0.787, 1.19, 1.19, -0.212, 0.426),
    9: (137.0, 0.0, -0.473, 0.729, -0.593, 0.719, -0.137),
    10: (-34.6, -0.0298, 0.0414, -0.133, 0.0911, -0.0589, 0.0384),
    11: (-0.834, 0.442, -0.492, 0.475, -0.0454, -0.123, 0.0375),
    12: (-7160.0, -0.168, 0.0706, -0.00646, -0.000234, -0.000168, 3.97e-05),
    13: (-5.43, -0.121, 0.066, -0.0287, 0.00671, -0.000801, 4.93e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-20.2, 0.442, 1.545),  # 1
    (-5.575, 0.2, None),
    (1.7, 0.229, 1.651),
    (1.467, 0.125, None),
    (0.0, 0.028, None),  # 5
    (4.897, 0.415, 1.545),
    (-1.673, 0.16, None),
    (-1.912, 0.2, 1.651),
    (-10.203, 0.207, None),
    (-6.754, 0.652, 1.545),  # 10
    (-0.705, 0.368, None),
    (5.267, 0.271, 1.535),
    (0.698, 0.293, None),
    (0.0, 0.11, 1.517),
    (0.0, 0.35, None),  # 15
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
