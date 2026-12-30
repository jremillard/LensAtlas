"""Miniature camera lens, 4 elements, 5.67 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.28  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.6598, 0.022711, -0.010369, 0.031523, -0.035682, 0.024398, -0.0075535, 0.0),
    2: (-90.0, 0.014612, -0.018379, 0.029984, -0.031326, 0.0074403, 0.0, -6.0211e-12),
    4: (0.05289, 0.081879, 0.0578, -0.16272, 0.15905, -0.064696, 2.8283e-12, 1.1074e-13),
    5: (-39.257, -0.1027, 0.29585, -0.33692, 0.21279, -0.071204, 0.010074, -2.5441e-06),
    6: (51.362, 0.11822, -0.28148, 0.41702, -0.37219, 0.18845, -0.05059, 0.0056623),
    7: (-37.573, -0.11371, 0.10388, -0.1311, 0.12147, -0.064204, 0.017126, -0.0017751),
    8: (-2.4763, 0.0017548, -0.058216, 0.036556, -0.011884, 0.0023426, -0.00024472, 1.0095e-05),
    9: (10.06, 0.032788, -0.052572, 0.028829, -0.0091928, 0.0017151, -0.00017126, 7.0704e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.844, 0.76, 1.544),  # 1
    (11.022, 0.072, None),
    (0.0, 0.662, None),
    (-1.519, 0.672, 1.65),
    (-2.416, 0.05, None),  # 5
    (-27.204, 0.743, 1.583),
    (-3.7, 1.027, None),
    (-3.305, 1.041, 1.65),
    (-10.055, 0.6, None),
    (0.0, 0.5, 1.517),  # 10
    (0.0, 0.634, None),  # 11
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
radius, thickness, index = ROWS[3]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[4][0], 0.0, None)], first=4))
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
print(json.dumps(out))
