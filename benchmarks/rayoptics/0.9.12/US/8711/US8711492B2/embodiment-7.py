"""Wide-angle lens, 6 elements, 3.17 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (17.0, 0.00040441, 0.00038426, -8.6446e-05, 1.1512e-05, 9.0564e-22),
    4: (13.0, 0.0027541, -0.0003248, -1.9008e-05, 3.6849e-05, 9.0564e-22),
    6: (-2.067, -0.0012185, -0.00089445, -1.0984e-05, 1.4234e-05, 0.0),
    7: (-0.42227, 0.0037043, -0.00043759, 1.2484e-05, -2.17e-06, 0.0),
    8: (-13.605, -0.0033786, 0.00012189, -4.4526e-06, 6.1548e-07, 7.9386e-21),
    9: (-4.1153, -0.00015655, 1.7091e-05, 5.4437e-06, -1.4187e-07, 7.9346e-21),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (66.716, 0.979, 1.713),  # 1
    (2.624, 2.089, None),
    (12.726, 3.8, 1.634),
    (39.635, 0.098, None),
    (0.0, 0.224, None),  # 5
    (18.339, 2.967, 1.535),
    (-3.039, 0.627, None),
    (4.683, 0.745, 1.65),
    (2.424, 0.562, None),
    (7.343, 0.6, 1.847),  # 10
    (5.354, 0.01, None),
    (5.354, 3.8, 1.729),
    (-10.197, 1.0, None),
    (0.0, 0.3, 1.517),
    (0.0, 0.5, None),  # 15
    (0.0, 0.55, 1.517),
    (0.0, 2.156, None),  # 17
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
