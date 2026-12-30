"""Wide-angle lens, 5 elements, 3.11 mm, f/2.24. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-3.6259, 0.031695, 0.52247, -6.4515, 41.199, -156.95, 360.3, -483.44, 341.85, -94.647),
    2: (-88.6691, 0.0055258, -0.78543, 5.8928, -35.996, 136.6, -325.07, 471.02, -379.89, 131.04),
    3: (-0.6749, -0.15107, 0.048949, -1.8439, 9.0226, -29.302, 59.343, -71.639, 47.712, -13.188),
    4: (-35.7741, -0.17599, 0.29993, 1.0546, -9.2579, 28.363, -48.606, 49.473, -28.017, 6.8138),
    5: (-1.1801, -0.47627, 0.9377, -0.59945, -2.5891, 9.054, -14.435, 13.069, -6.4565, 1.3455),
    6: (-21.9222, -0.13589, -0.062987, 0.49425, -1.016, 1.0833, -0.64105, 0.18101, -0.014069, 0.0014288),
    7: (11.6728, 0.030001, -0.26374, 0.33757, -0.10978, -0.60562, 1.2836, -1.1774, 0.52418, -0.091189),
    8: (-5.2796, -0.39265, 1.0746, -2.5939, 4.0484, -4.04, 2.5615, -0.98709, 0.20955, -0.018758),
    9: (16.6558, -0.11952, -0.12062, 0.12062, 0.1087, -0.25076, 0.20397, -0.096226, 0.028981, -0.0056653),
    10: (-4.8346, -0.11157, 0.046594, -0.011441, 0.0054644, -0.0066694, 0.0047905, -0.0020012, 0.00052295, -8.7114e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.8219, 0.57, 1.55),  # 1
    (5.1939, 0.24, None),
    (9.9153, 0.22, 1.67),
    (2.9792, 0.0526, None),
    (2.2218, 0.3793, 1.55),  # 5
    (5.0646, 0.4377, None),
    (-7.2275, 0.7629, 1.55),
    (-0.7098, 0.1023, None),
    (11.4222, 0.4, 1.54),
    (0.6413, 0.5039, None),  # 10
    (0.0, 0.21, 1.52),
    (0.0, 0.4914, None),  # 12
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
