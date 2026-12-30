"""Miniature camera lens, 5 elements, 4.08 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-10.795, 0.30436, -0.37124, 0.35791, -0.17598, 0.0, 0.0, 0.0),
    3: (-49.382, -0.40451, 0.95307, -1.1982, 0.66358, -0.13442, 0.0, 0.0),
    4: (-90.0, -0.38179, 1.0216, -1.0146, 0.11342, 0.43467, -0.18047, 0.0),
    5: (1.2278, -0.096783, 0.29744, -0.1059, -0.19943, 0.18942, 0.0, 0.0),
    6: (-90.0, -0.18764, -0.019189, 0.18796, -0.3592, 0.35478, -0.14651, 0.0),
    7: (-41.536, -0.14437, 0.027602, -0.0027112, 0.0069894, 7.1288e-11, 0.0, 0.0),
    8: (8.1089, -0.0093816, 0.0035832, -0.013016, 0.01499, -0.0053479, 0.00061576, 0.0),
    9: (-2.1782, 0.027044, -0.032901, 0.025862, -0.0065797, 0.00052052, 0.0, 0.0),
    10: (-0.65288, 0.002408, -0.01496, 0.0083843, -0.0017114, 0.00015899, -5.7324e-06, 0.0),
    11: (-9.6482, -0.036216, 0.0087673, -0.0019865, 0.00027276, -1.7267e-05, 2.1958e-07, 1.1451e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.273, None),  # 1
    (1.602, 0.628, 1.544),
    (6.696, 0.036, None),
    (5.47, 0.24, 1.64),
    (3.153, 0.47, None),  # 5
    (-72.212, 0.35, 1.64),
    (12.134, 0.326, None),
    (-7.268, 0.831, 1.544),
    (-1.2, 0.535, None),
    (-4.376, 0.4, 1.544),  # 10
    (1.815, 0.6, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.341, None),  # 13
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
