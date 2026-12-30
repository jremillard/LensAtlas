"""Wide-angle lens, 5 elements, 0.642 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.032  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    4: (-1.0353, 0.18704, -0.21132, 0.40142, -0.5835, 0.42784, -0.17345, 0.04024, -0.0050363, 0.00026445),
    5: (-1.7361, 0.86073, -0.6376, 0.8563, -2.8713, 4.1012, -2.9435, 1.1486, -0.23259, 0.01906),
    6: (12.317, 0.034403, -0.067779, 0.1866, -0.28726, 0.22606, -0.074052, -0.0054785, 0.009218, -0.0016436),
    7: (-4.3726, -0.0076727, -0.0089239, 0.077673, -0.20506, 0.28341, -0.22538, 0.10432, -0.026455, 0.0027801),
    8: (-9.3377, 0.34453, 0.089329, -5.1147, 36.884, -174.01, 560.08, -1172.7, 1427.1, -757.46),
    9: (-0.14016, 1.2694, -1.2498, -2.9917, 21.731, -98.074, 308.3, -567.56, 547.54, -219.29),
    10: (-0.14016, 1.2694, -1.2498, -2.9917, 21.731, -98.074, 308.3, -567.56, 547.54, -219.29),
    11: (-2.0931, 0.10438, -0.58558, 4.6533, -20.95, 59.941, -110.65, 129.51, -87.937, 26.606),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -4.474, None),  # 1
    (6.881, 0.041, 2.0371),
    (1.886, 0.846, None),
    (1.151, 0.251, 1.5444),
    (0.604, 1.652, None),  # 5
    (-5.853, 0.936, 1.6613),
    (-1.467, 0.654, None),
    (3.196, 0.526, 1.6613),
    (1.065, 0.0, None),
    (1.065, 1.107, 1.5444),  # 10
    (-1.593, 1.316, None),
    (0.0, 0.21, 1.5233),
    (0.0, 0.131, None),  # 13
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
