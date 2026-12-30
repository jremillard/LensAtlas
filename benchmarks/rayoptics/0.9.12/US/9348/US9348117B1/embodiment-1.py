"""Miniature camera lens, 5 elements, 3.74 mm, f/2.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-4.394, 0.18141, -0.093665, 0.16431, -0.35183, 0.4619, -0.24315, 0.0),
    3: (-14.812, -0.28851, 0.8971, -1.1693, 0.33751, 0.30442, -0.215, 0.0),
    4: (-48.583, -0.35954, 1.2212, -1.7771, 1.0608, -0.24494, 0.0, 0.0),
    5: (-17.428, 0.041942, 0.25207, -0.17041, -0.13611, 0.21872, 0.0, 0.0),
    6: (-3.3227, -0.29512, 0.19462, -0.36206, 0.45648, -0.177, 0.0080172, 0.0),
    7: (-43.086, -0.23886, 0.18504, -0.23038, 0.21156, -0.068044, 0.0055731, 0.0),
    8: (-2.0953, -0.054352, 0.10867, -0.037278, -0.0026711, 0.0030561, -0.00039999, 0.0),
    9: (-2.5465, -0.025219, -0.018432, 0.070124, -0.019049, -0.0088239, 0.0046844, -0.00058551),
    10: (0.93168, -0.16629, 0.1596, -0.10975, 0.048048, -0.011787, 0.0014916, -7.6309e-05),
    11: (-9.8572, -0.11859, 0.075663, -0.038492, 0.01233, -0.0023884, 0.00025424, -1.1222e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.317, None),  # 1
    (1.441, 0.677, 1.544),
    (14.495, 0.037, None),
    (7.53, 0.25, 1.639),
    (2.33, 0.385, None),  # 5
    (10.837, 0.27, 1.639),
    (9.073, 0.251, None),
    (-4.374, 0.753, 1.544),
    (-1.036, 0.393, None),
    (-6.757, 0.309, 1.544),  # 10
    (1.446, 0.5, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.455, None),  # 13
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
radius, thickness, index = ROWS[1]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[2][0], 0.0, None)], first=2))
radius, thickness, index = ROWS[3]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[4][0], 0.0, None)], first=4))
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
print(json.dumps(out))
