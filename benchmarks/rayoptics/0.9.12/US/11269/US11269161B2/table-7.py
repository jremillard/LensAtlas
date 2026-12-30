"""Miniature camera lens, 6 elements, 4.68 mm, f/1.79. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-1.043, 0.013, 0.084, -0.316, 0.744, -1.079, 0.974, -0.533, 0.161, -0.021),
    2: (-24.591, -0.053, 0.01, 0.197, -0.567, 0.875, -0.833, 0.48, -0.153, 0.02),
    3: (21.704, -0.132, 0.113, 0.17, -0.696, 1.211, -1.3, 0.863, -0.32, 0.05),
    4: (5.196, -0.081, 0.117, 0.009, -0.189, 0.371, -0.517, 0.507, -0.279, 0.064),
    5: (-93.852, -0.097, 0.056, -0.149, 0.359, -0.952, 1.666, -1.656, 0.854, -0.176),
    6: (-39.904, -0.127, 0.217, -0.737, 1.709, -2.659, 2.645, -1.605, 0.539, -0.076),
    7: (-26.084, -0.085, 0.037, 0.03, -0.087, 0.085, -0.047, 0.016, -0.003, 0.0),
    8: (-21.64, -0.071, 0.006, 0.035, -0.041, 0.024, -0.008, 0.002, 0.0, 0.0),
    9: (-27.31, 0.011, -0.014, -0.003, 0.006, -0.003, 0.001, 0.0, 0.0, 0.0),
    10: (-1.61, 0.081, -0.028, -0.003, 0.008, -0.004, 0.001, 0.0, 0.0, 0.0),
    11: (-8.57, -0.039, -0.018, 0.018, -0.006, 0.001, 0.0, 0.0, 0.0, 0.0),
    12: (-2.106, -0.07, 0.016, -0.002, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.764, 0.697, 1.546),  # 1
    (5.715, 0.115, None),
    (6.402, 0.218, 1.678),
    (3.504, 0.453, None),
    (17.896, 0.308, 1.62),  # 5
    (24.973, 0.431, None),
    (3.075, 0.265, 1.678),
    (2.596, 0.395, None),
    (5.64, 0.654, 1.546),
    (-2.776, 0.631, None),  # 10
    (-2.664, 0.36, 1.546),
    (3.654, 0.102, None),
    (0.0, 0.11, 1.518),
    (0.0, 0.658, None),  # 14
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
