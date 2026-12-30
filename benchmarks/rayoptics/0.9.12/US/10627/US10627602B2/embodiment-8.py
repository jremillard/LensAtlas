"""Miniature camera lens, 6 elements, 4.05 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.70129, -0.0079981, -0.0080566, -0.0092931, 0.021763, -0.022931, 0.0064086, 0.0),
    2: (-11.205, -0.30247, 0.71732, -0.9794, 0.7452, -0.2988, 0.049305, 0.0),
    3: (90.0, -0.31, 0.80721, -1.2003, 1.0022, -0.43139, 0.076382, 0.0),
    4: (-90.0, -0.091029, 0.17385, -0.31873, 0.28657, -0.086901, 0.0, 0.0),
    6: (14.342, -0.17389, -0.041668, 0.073999, -0.014044, 0.0, 0.0, 0.0),
    7: (3.727, -0.11155, -0.089713, 0.09185, -0.08355, 0.050048, 0.0, 0.0),
    8: (-9.7068, 0.16449, -0.1624, 0.066226, -0.080463, 0.032558, 0.0, 0.0),
    9: (-6.0997, -0.021474, 0.057743, -0.00062398, -0.070983, 0.047467, -0.0092918, 0.0),
    10: (-8.3928, -0.074489, -0.034598, 0.055892, -0.047757, 0.017683, -0.0022166, 0.0),
    11: (-1.1923, -0.17757, 0.075968, -0.038184, 0.013288, -0.003081, 0.00034172, -6.163e-06),
    12: (-0.034158, -0.21777, 0.12061, -0.059981, 0.023698, -0.0061277, 0.00086324, -4.9608e-05),
    13: (-7.8018, -0.096614, 0.047908, -0.020474, 0.0060972, -0.0010703, 9.7679e-05, -3.5773e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.122, 0.674, 1.544),  # 1
    (-43.471, 0.031, None),
    (-28.82, 0.23, 1.66),
    (25.083, 0.2, None),
    (0.0, 0.495, None),  # 5
    (6.668, 0.252, 1.544),
    (4.581, 0.281, None),
    (-2.643, 0.385, 1.544),
    (-2.494, 0.031, None),
    (1.726, 0.519, 1.544),  # 10
    (1.753, 0.65, None),
    (3.089, 0.526, 1.639),
    (1.847, 0.4, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.165, None),  # 15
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
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
radius, thickness, index = ROWS[11]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[12][0], 0.0, None)], first=12))
print(json.dumps(out))
