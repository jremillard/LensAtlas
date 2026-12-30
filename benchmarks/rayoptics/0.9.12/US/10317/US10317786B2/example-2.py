"""Projection lens, 30 elements, 7.967 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 50
EPD = 0.4  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (8.1195, 3.2138e-06, -1.1472e-09, 5.9904e-13, 3.5475e-17, 0.0),
    36: (0.0, 1.4756e-05, -1.8601e-08, 2.8475e-11, -3.3065e-14, 1.7008e-17),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (127.246, 7.9, 1.70154),  # 1
    (58.561, 11.368, None),
    (76.058, 5.7, 1.834),
    (37.299, 13.571, None),
    (111.747, 9.0, 1.83404),  # 5
    (32.61, 17.943, None),
    (337.299, 2.9, 1.834),
    (49.585, 16.9, None),
    (-31.194, 3.0, 1.84666),
    (-172.867, 9.9, None),  # 10
    (-69.138, 9.702, 1.91082),
    (-49.543, 1.558, None),
    (-293.39, 14.071, 1.90366),
    (-65.725, 0.3, None),
    (91.438, 8.758, 1.834),  # 15
    (273.355, 40.47, None),
    (0.0, 50.0, 1.5168),
    (0.0, 2.804, None),
    (-136.156, 1.8, 1.60342),
    (38.009, 2.465, None),  # 20
    (51.865, 9.041, 1.437),
    (-55.273, 0.3, None),
    (43.509, 9.987, 1.437),
    (-112.447, 1.315, None),
    (88.298, 2.2, 1.8061),  # 25
    (32.146, 6.853, None),
    (55.875, 15.616, 1.437),
    (-31.575, 0.329, None),
    (-35.898, 2.3, 1.8061),
    (-70.078, 0.3, None),  # 30
    (42.131, 13.558, 1.437),
    (-69.422, 1.448, None),
    (-147.625, 2.4, 1.62004),
    (28.974, 11.077, None),
    (-110.325, 4.931, 1.8086),  # 35
    (-41.146, 3.0, None),
    (82.753, 6.52, 1.85478),
    (-1029.192, 3.0, None),
    (45.402, 7.079, 1.80518),
    (123.932, 8.023, None),  # 40
    (0.0, 21.319, None),
    (-33.915, 5.835, 1.5168),
    (-26.22, 1.81, None),
    (-25.677, 1.9, 1.8061),
    (352.708, 8.385, None),  # 45
    (-39.914, 8.492, 1.91082),
    (-29.045, 14.298, None),
    (854.653, 10.443, 1.58913),
    (-48.613, 59.995, None),
    (0.0, 13.1, None),  # 50
    (356.232, 5.631, 1.437),
    (-44.256, 2.058, None),
    (-41.295, 1.7, 1.8061),
    (64.873, 0.726, None),
    (40.765, 8.585, 1.437),  # 55
    (-44.784, 4.602, None),
    (76.791, 5.395, 1.59282),
    (-228.176, 10.304, None),
    (-27.272, 2.239, 1.8061),
    (341.173, 2.892, None),  # 60
    (-702.129, 12.707, 1.55032),
    (-33.767, 0.3, None),
    (363.481, 8.397, 1.80518),
    (-78.776, 16.0, None),
    (0.0, 85.0, 1.5168),  # 65
    (0.0, 4.0, None),
    (0.0, 3.0, 1.48749),
    (0.0, 1.5, None),  # 68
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
# The patent leaves out the minus sign.
out["f"] = abs(focal_length(lens))
print(json.dumps(out))
