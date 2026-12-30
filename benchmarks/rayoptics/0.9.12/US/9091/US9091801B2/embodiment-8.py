"""Miniature camera lens, 5 elements, 3.82 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-0.12346, -0.018157, 0.082283, -0.23762, 0.31299, -0.20931, 0.043794, 0.00078381),
    3: (-30.0, -0.10745, -0.13304, 0.77007, -1.3526, 1.2662, -0.47683, 0.0),
    4: (-4.9786, -0.2447, 0.046385, 0.68759, -1.1821, 0.99409, -0.29315, 0.0),
    5: (-3.7701, -0.082023, -0.041113, 0.26691, -0.15525, -0.38329, 0.36402, 0.0),
    6: (5.0, -0.16085, -0.19083, -0.2348, 2.0969, -5.0537, 5.2338, -1.9447),
    7: (-14.439, -0.10917, -0.052213, -0.57076, 1.9328, -2.6397, 1.7543, -0.43463),
    8: (5.0, 0.31183, -0.59009, 0.57072, -0.39378, 0.15783, -0.030195, 0.0019712),
    9: (-9.0908, 0.12505, -0.16324, 0.089614, -0.038718, 0.01224, -0.002146, 0.00014975),
    10: (-1.6809, -0.33515, 0.20175, -0.07208, 0.016717, -0.00243, 0.00019975, -7.0999e-06),
    11: (-3.5257, -0.15152, 0.085755, -0.0384, 0.01132, -0.0019632, 0.00017934, -6.6349e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.255, None),  # 1
    (1.506, 0.559, 1.535),
    (3.434, 0.05, None),
    (3.142, 0.244, 1.543),
    (3.841, 0.443, None),  # 5
    (-4.936, 0.355, 1.634),
    (-5.883, 0.49, None),
    (28.331, 0.415, 1.583),
    (7.954, 0.09, None),
    (1.833, 0.978, 1.53),  # 10
    (1.495, 0.45, None),
    (0.0, 0.2, 1.517),
    (0.0, 0.33, None),  # 13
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
