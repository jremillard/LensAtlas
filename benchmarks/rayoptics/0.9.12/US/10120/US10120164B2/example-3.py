"""Miniature camera lens, 5 elements, 6.08 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.31  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.3338, 0.011225, 0.0016558, 0.0094999, -0.0094671, 0.0039635, 0.0011822, -0.0012047),
    2: (-100.0, -0.020278, 0.068305, -0.076622, 0.052327, -0.030432, 0.015231, -0.0039067),
    3: (48.3971, -0.055093, 0.20505, -0.19175, 0.036162, 0.13195, -0.12802, 0.042721),
    4: (-48.6876, 0.044541, 0.023135, 0.11371, -0.37603, 0.59458, -0.45631, 0.15098),
    5: (-41.7534, -0.14148, -0.28639, 0.53841, -1.1108, 1.2023, -0.39545, -0.10943),
    6: (32.5708, 0.043236, -0.73979, 1.3601, -1.5481, 1.2427, -0.61655, 0.11745),
    7: (-30.3428, 0.12355, -0.61948, 1.2618, -1.1382, 0.4494, -0.035113, -0.022379),
    8: (-99.9409, 0.10372, -0.29789, 0.67055, -0.95194, 0.81013, -0.37262, 0.07051),
    9: (-8.7731, -0.073339, -0.035514, 0.052421, -0.044522, 0.020518, -0.0047744, 0.00054684),
    10: (46.2104, -0.040084, -0.032465, 0.030579, -0.016091, 0.0048954, -0.00081165, 5.5324e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.5873, 0.8361, 1.54),  # 1
    (-14.7828, 0.1418, None),
    (-7.664, 0.2534, 1.64),
    (3.9937, 1.0644, None),
    (7.6019, 0.306, 1.64),  # 5
    (-7.4497, 0.0758, None),
    (-2.7102, 0.24, 1.54),
    (62.7532, 0.973, None),
    (-5.915, 0.8894, 1.54),
    (-189.7707, 0.4844, None),  # 10
    (0.0, 0.21, 1.52),
    (0.0, 0.2076, None),  # 12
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
