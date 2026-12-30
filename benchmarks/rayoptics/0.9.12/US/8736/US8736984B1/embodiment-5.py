"""Miniature camera lens, 5 elements, 2.69 mm, f/2.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.13  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.37117, -0.012314, 0.036489, 0.054296, -0.12933, 0.49301, -0.71684, 0.0),
    2: (-53.035, -0.17358, 0.79441, -1.668, 2.0857, -4.0436, 5.309, 0.0),
    4: (-80.205, -0.26986, -1.6659, 10.381, -16.659, -70.086, 193.6, 0.0),
    5: (-8.1337, -0.41368, 0.72117, -0.4252, 2.5484, -16.687, 28.639, 0.0),
    6: (11.801, -0.29584, 0.1841, -0.65961, 6.9006, -15.48, 15.864, -6.3652),
    7: (0.26922, -0.11855, -0.6061, 1.0291, -0.77548, 0.90578, -0.3098, 0.0),
    8: (-0.26842, 0.18343, -1.5809, 3.8848, -5.4758, 1.0735, 5.5965, -4.9032),
    9: (-0.7326, -0.31414, 0.94158, -1.7772, 2.0374, -1.4172, -0.92227, 1.6034),
    10: (-53.048, -1.4638, 2.1267, -2.6721, 1.6052, -1.1513, 0.92937, -1.7254),
    11: (-6.8779, -0.44744, 0.57397, -0.60491, 0.41476, -0.18434, 0.046499, 0.004788),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.335, 0.442, 1.544),  # 1
    (17.407, 0.074, None),
    (0.0, 0.093, None),
    (2.376, 0.22, 1.64),
    (1.107, 0.113, None),  # 5
    (3.084, 0.541, 1.544),
    (-1.238, 0.141, None),
    (-0.966, 0.36, 1.64),
    (-1.229, 0.126, None),
    (7.272, 0.551, 1.544),  # 10
    (1.037, 0.3, None),
    (0.0, 0.2, 1.517),
    (0.0, 0.239, None),  # 13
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
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
print(json.dumps(out))
