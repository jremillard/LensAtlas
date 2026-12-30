"""Miniature camera lens, 6 elements, 5.41 mm, f/1.90. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-2.4622, 0.036684, 0.00287, -0.0108, 0.019352, -0.02021, 0.013395, -0.00554, 0.001307, -0.00014),
    2: (-2.4242, -0.0243, 0.017295, 0.002467, -0.02664, 0.041513, -0.0359, 0.018126, -0.00496, 0.000564),
    3: (-13.1735, -0.03326, 0.032541, -0.01026, -0.00558, 0.01659, -0.01764, 0.010677, -0.00344, 0.000458),
    4: (-6.6647, -0.00043, 0.015518, 0.028795, -0.10931, 0.22092, -0.2708, 0.2024, -0.08425, 0.015157),
    5: (-4.6045, -0.04662, -0.03172, 0.12984, -0.41361, 0.77765, -0.90144, 0.63019, -0.24391, 0.04035),
    6: (-71.6299, -0.09225, 0.038619, -0.04702, 0.057997, -0.0627, 0.04087, -0.01483, 0.002808, -0.00019),
    7: (50.0, -0.12796, 0.063824, -0.04946, 0.066265, -0.07447, 0.047203, -0.01726, 0.003755, -0.0004),
    8: (50.0, -0.09542, 0.033585, -0.01084, 0.011355, -0.01319, 0.007992, -0.00272, 0.000532, -4.7e-05),
    9: (-71.5979, -0.02599, -0.0179, 0.013793, -0.0103, 0.006347, -0.00257, 0.000613, -7.6e-05, 3.81e-06),
    10: (-4.3849, -5.5e-05, -0.01566, 0.006524, -0.00213, 0.000793, -0.0002, 2.64e-05, -1.7e-06, 4.11e-08),
    11: (0.1592, -0.07582, 0.024301, -0.00297, 9.76e-05, 1.76e-05, -2.5e-06, 1.48e-07, -4.2e-09, 4.83e-11),
    12: (-14.936, -0.0404, 0.010721, -0.00192, 0.000244, -2.4e-05, 1.79e-06, -9.2e-08, 2.88e-09, -4.1e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.0384, 0.853, 1.55),  # 1
    (11.6331, 0.1069, None),
    (10.1378, 0.4094, 1.68),
    (4.1706, 0.45, None),
    (-20.9947, 0.4082, 1.55),  # 5
    (-31.0941, 0.1371, None),
    (-261.646, 0.3613, 1.67),
    (-786.351, 0.5683, None),
    (16.6836, 0.6385, 1.55),
    (-3.952, 1.0169, None),  # 10
    (-5.0954, 0.4867, 1.54),
    (3.2264, 0.4758, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.1434, None),  # 14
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
