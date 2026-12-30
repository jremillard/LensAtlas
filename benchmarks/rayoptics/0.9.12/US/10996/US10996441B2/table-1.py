"""Miniature camera lens, 7 elements, 4.28 mm, f/1.68. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-1.9035, 0.017749, -0.002694, -0.019584, 0.032116, -0.03241, 0.020402, -0.0085512, 0.0028767, -0.00055298),
    2: (-9.2159, 0.0036391, -0.070184, 0.076346, -0.10627, 0.21212, -0.25649, 0.17166, -0.058628, 0.007905),
    3: (-8.1132, 0.056938, -0.096603, 0.095734, -0.17536, 0.40484, -0.51862, 0.36356, -0.13252, 0.019592),
    4: (-22.6435, -0.040895, -0.052498, -0.21895, 1.2216, -2.4184, 2.5493, -1.5097, 0.47318, -0.061082),
    5: (0.0, -0.066623, -0.0076874, -0.059985, 0.69433, -1.5205, 1.5099, -0.70806, 0.11543, 0.0070124),
    6: (-0.8407, -0.016513, -0.1008, 0.83575, -2.7989, 5.9221, -8.0264, 6.664, -3.0562, 0.59068),
    7: (0.0, -0.046449, -0.0055553, -0.43871, 1.668, -3.3224, 3.9891, -2.9277, 1.2371, -0.23241),
    8: (-7.6505, 0.026751, -0.024337, -0.4184, 0.99294, -1.2553, 0.93715, -0.39051, 0.08315, -0.0071586),
    9: (0.0, -0.037179, 0.34474, -1.1544, 2.0515, -2.353, 1.6997, -0.72552, 0.16434, -0.015005),
    10: (-8.1032, -0.25608, 0.5427, -0.94663, 1.154, -0.97467, 0.54496, -0.18856, 0.036163, -0.0029236),
    11: (-20.4013, -0.068813, 0.043271, -0.045366, 0.011769, 0.0032127, -0.0065825, 0.0036253, -0.00081181, 6.3474e-05),
    12: (0.0, -0.068434, 0.11014, -0.12686, 0.091266, -0.050465, 0.019753, -0.0047013, 0.00059563, -3.0731e-05),
    13: (-0.7996, 0.033172, 0.027923, -0.05695, 0.045697, -0.018195, 0.0040898, -0.00053336, 3.7889e-05, -1.1394e-06),
    14: (0.0, 0.02551, -0.041925, 0.023043, -0.0074193, 0.0014323, -0.00016938, 1.225e-05, -4.9657e-07, 8.1197e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.9289, 0.4726, 1.54),  # 1
    (2.8148, 0.1199, None),
    (2.2841, 0.5512, 1.55),
    (14.4867, 0.0305, None),
    (8.3992, 0.2209, 1.67),  # 5
    (3.1767, 0.3797, None),
    (43.8905, 0.4147, 1.55),
    (-11.2635, 0.1647, None),
    (-8.7503, 0.3632, 1.67),
    (21.432, 0.268, None),  # 10
    (2.237, 0.5665, 1.55),
    (-5.3712, 0.3751, None),
    (-1.4081, 0.3, 1.54),
    (39.947, 0.6103, None),
    (0.0, 0.21, 1.52),  # 15
    (0.0, 0.1, None),  # 16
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
