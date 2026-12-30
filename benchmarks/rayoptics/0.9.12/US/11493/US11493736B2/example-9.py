"""Miniature camera lens, 7 elements, 3.92 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    1: (0.0, -0.0095866, 0.0052719, 0.005182, -0.0032452, 0.00065586, -4.4698e-05, 0.0, 0.0),
    2: (0.0, 0.14471, -0.27102, 0.13216, -0.021324, 0.0005041, -0.00017142, 0.0, 0.0),
    3: (0.0, 0.17286, -0.28637, 0.14821, -0.030929, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, 0.11279, -0.069714, 0.058745, 0.0027215, -0.029683, 0.0085912, 0.0, 0.0),
    5: (-13.7312, 0.11644, -0.33036, 0.27339, -0.079918, 0.0042495, 0.00090397, 0.0, 0.0),
    6: (-4.0326, -0.060775, 0.094675, -0.24607, 0.22687, -0.063796, 0.0025335, 0.0, 0.0),
    7: (18.1039, 0.1468, 0.019456, 0.36645, -0.97511, 1.1287, -0.52173, 0.0, 0.0),
    8: (-95.3547, 0.049214, 0.035351, -0.12087, 0.55527, -0.75551, 0.25598, 0.0, 0.0),
    9: (3.2636, -0.038639, 0.1188, -0.35272, 1.3308, -1.4728, 0.63374, 0.0, 0.0),
    10: (3.363, -0.19191, 0.21993, -0.37979, 0.96021, -0.89971, 0.29876, 0.0, 0.0),
    11: (99.0, -0.25073, 0.25558, -0.64947, 1.4144, -1.4899, 0.79847, -0.21529, 0.023207),
    12: (-0.3728, -0.068224, -0.0087659, 0.11236, -0.26503, 0.36016, -0.24123, 0.077025, -0.0095297),
    13: (-54.497, -0.22609, 0.035703, 0.031612, -0.016655, 0.0036647, -0.00043158, 2.6666e-05, -6.8243e-07),
    14: (-7.4881, -0.10905, 0.031278, -0.0064551, 0.00080681, -5.5998e-05, 2.124e-06, -4.1221e-08, 3.1958e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.8943, 0.2306, 1.54),  # 1
    (2.2291, 0.01, None),
    (2.2005, 0.3764, 1.55),
    (-12.2137, 0.01, None),
    (1.7957, 0.21, 1.67),  # 5
    (1.3765, 0.0876, None),
    (5.2308, 0.3234, 1.54),
    (-31.5573, 0.4646, None),
    (-1.8326, 0.27, 1.67),
    (-2.5975, 0.105, None),  # 10
    (-12.0725, 0.5426, 1.55),
    (-2.376, 0.794, None),
    (3.141, 0.4545, 1.54),
    (1.2788, 0.4061, None),
    (0.0, 0.21, 1.52),  # 15
    (0.0, 0.4053, None),  # 16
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
radius, thickness, index = ROWS[10]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[11][0], 0.0, None)], first=11))
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
radius, thickness, index = ROWS[12]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[13][0], 0.0, None)], first=13))
radius, thickness, index = ROWS[4]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[6]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[8]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
print(json.dumps(out))
