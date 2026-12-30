"""Miniature camera lens, 6 elements, 3.96 mm, f/1.96. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-1.0062, 0.025918, 0.055567, -0.18517, 0.3975, -0.49676, 0.32878, -0.095524),
    2: (-3.3353, -0.21398, 0.35598, -0.25683, -0.15899, 0.44196, -0.33449, 0.08701),
    3: (-0.4395, -0.31693, 0.5256, -0.39607, 0.12353, -0.083233, 0.16509, -0.084579),
    4: (0.4524, -0.15931, 0.25873, -0.063547, -0.12987, 0.057393, 0.15269, -0.07954),
    5: (-0.999, -0.081614, 0.050339, -0.31834, 0.60835, -0.54596, 0.042817, 0.16626),
    6: (-1.0001, -0.081042, 0.11272, -0.34788, 0.32556, -0.070829, -0.096216, 0.060695),
    7: (-1.3193, -0.1243, 0.44538, -0.95244, 1.1858, -0.80801, 0.2884, -0.044186),
    8: (-1.6211, -0.036851, 0.14466, -0.4232, 0.57609, -0.35807, 0.10422, -0.01164),
    9: (14.5392, 0.25678, -0.39213, 0.31649, -0.21166, 0.098954, -0.027613, 0.0033715),
    10: (0.2986, 0.14291, -0.067793, -0.04427, 0.047483, -0.018132, 0.003275, -0.00023144),
    11: (-0.9205, -0.26971, 0.098649, -0.019975, 0.0027735, -0.00028737, 2.0204e-05, -6.7592e-07),
    12: (-1.0267, -0.25556, 0.12203, -0.046321, 0.011261, -0.0015963, 0.00011974, -3.6602e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.5527, 0.5756, 1.544),  # 1
    (4.5314, 0.0668, None),
    (2.9058, 0.225, 1.651),
    (2.1234, 0.2999, None),
    (8.5458, 0.4224, 1.535),  # 5
    (-17.5072, 0.2491, None),
    (-2.5126, 0.3, 1.651),
    (-2.953, 0.1352, None),
    (12.0546, 0.3758, 1.535),
    (-589.4029, 0.3106, None),  # 10
    (2.446, 0.6983, 1.535),
    (1.4092, 0.6254, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.2358, None),  # 14
]


def build(table, distance=1e10, first=1):
    """first: number of the first row in the lens."""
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
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
radius, thickness, index = ROWS[4]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[6]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[8]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
radius, thickness, index = ROWS[10]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[11][0], 0.0, None)], first=11))
print(json.dumps(out))
