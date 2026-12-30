"""Miniature camera lens, 5 elements, 3.76 mm, f/1.79. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.1451, 0.0052087, 0.027536, -0.00067676, -0.20564, 0.63126, -0.85191, 0.60203, -0.21653, 0.032373),
    2: (38.5616, -0.20011, -0.43461, 7.227, -30.995, 71.669, -98.775, 80.97, -36.538, 7.0247),
    3: (-28.3207, -0.17374, -0.46867, 7.3205, -30.643, 69.123, -92.202, 72.136, -30.425, 5.3163),
    4: (2.0764, -0.11659, 0.27381, -1.4932, 9.2327, -33.382, 69.408, -82.875, 52.889, -13.944),
    5: (-99.0, -0.14651, 0.25749, -1.8668, 7.4183, -18.131, 27.251, -24.546, 12.073, -2.4469),
    6: (-1.1689, -0.12692, 0.17249, -0.95316, 2.8098, -5.2269, 6.1551, -4.4483, 1.7987, -0.30782),
    7: (-98.2325, -0.019927, -0.010302, -0.10463, 0.18961, -0.17387, 0.081264, -0.017947, 0.0013713, 3.2655e-05),
    8: (-0.1704, -0.063232, 0.23005, -0.47257, 0.5953, -0.46349, 0.22369, -0.064765, 0.010275, -0.00068627),
    9: (-27.015, -0.67778, 0.60959, -0.34161, 0.14191, -0.043612, 0.0093925, -0.0013174, 0.00010713, -3.8149e-06),
    10: (-5.8568, -0.30931, 0.25908, -0.14301, 0.053651, -0.013755, 0.002341, -0.00025104, 1.5265e-05, -3.9861e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.5299, 0.7297, 1.546),  # 1
    (6.6653, 0.03, None),
    (3.8473, 0.25, 1.666),
    (2.1889, 0.3936, None),
    (173.897, 0.371, 1.546),  # 5
    (-20.8876, 0.5107, None),
    (124.6009, 0.6397, 1.546),
    (-2.0687, 0.3444, None),
    (1.5548, 0.2542, 1.536),
    (0.7285, 0.2627, None),  # 10
    (0.0, 0.21, 1.517),
    (0.0, 0.504, None),  # 12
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
print(json.dumps(out))
