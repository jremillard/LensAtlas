"""Miniature camera lens, 6 elements, 3.413 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-9.85512, -0.00109654, -0.0242392, 0.016726, -0.0307911, 0.0, 0.0),
    3: (33.075908, -0.0501247, -0.0329618, 0.00672303, -0.0182157, 0.0, 0.0),
    4: (49.837327, -0.0875059, -0.0500079, 0.0148278, -0.0313209, 0.0, 0.0),
    5: (-28.577922, -0.0168243, -0.00587559, 0.000622816, 2.91751e-05, 0.0, 0.0),
    6: (-29.256708, -0.0190478, 0.00391565, -0.000483332, -5.28454e-05, 0.0, 0.0),
    7: (50.0, -0.00601034, 0.00415436, 0.000358898, -0.000694498, 0.0, 0.0),
    8: (-4.538533, 0.0377821, 0.00250879, -0.0016475, -0.000318088, 0.0, 0.0),
    9: (-4.979675, -0.0410811, -0.00145167, 0.000949143, -3.6709e-05, 0.0, 0.0),
    10: (-0.240487, 0.00738282, -0.000657414, 0.00045386, -7.04502e-05, 0.0, 0.0),
    11: (-9.448272, 0.047984, -0.00283038, 1.33374e-05, -1.42563e-05, 0.0, 0.0),
    12: (-3.396288, -0.0290907, -0.00118895, 0.000670672, -4.26366e-05, 4.19554e-06, -3.84531e-07),
    13: (-2.208444, -0.042129, 0.00538169, -0.000405937, -1.89463e-05, 7.89908e-06, -4.8128e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.022515, None),  # 1
    (4.24829, 0.642602, 1.585),
    (-18.1329, 0.670088, None),
    (-8.4625, 0.319658, 1.601),
    (3.52781, 0.07536, None),  # 5
    (3.6478, 0.900314, 1.565),
    (-53.6219, 0.277289, None),
    (-1.918, 0.862184, 1.565),
    (-2.09713, 0.05, None),
    (3.65405, 0.947617, 1.565),  # 10
    (-1.96828, 0.05, None),
    (0.97772, 0.3, 1.64),
    (0.57934, 1.00641, None),
    (0.0, 0.2, 1.517),
    (0.0, 0.486298, None),  # 15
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
radius, thickness, index = ROWS[11]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[12][0], 0.0, None)], first=12))
print(json.dumps(out))
