"""Wide-angle lens, 6 elements, 3.215 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.486403, 0.0204365, -0.00022314, -0.0138724, -0.0343174, 0.0, 0.0),
    3: (20.037896, -0.0264263, -0.0414775, 0.0290103, -0.0951296, 0.0, 0.0),
    4: (-47.836825, -0.0623748, -0.0813771, 0.0458996, -0.0548557, 0.0, 0.0),
    5: (-29.024308, -0.0489634, -0.0198137, 0.00331295, 0.00563444, 0.0, 0.0),
    6: (-50.0, -0.0736367, 0.0149424, 0.0062523, -0.00222654, 0.0, 0.0),
    7: (-50.0, -0.0544326, 0.000126389, -0.00965532, 0.00131869, 0.0, 0.0),
    8: (-50.0, 0.031055, -0.0153251, -0.00064436, 0.000432109, 1.12574e-05, -1.67195e-05),
    9: (0.852, -0.00678629, 0.00669398, 0.000822081, -0.000279839, 0.0, 0.0),
    10: (-50.0, -0.0952025, -5.50756e-05, 0.00193277, 0.000334627, -2.83487e-06, -2.29381e-06),
    11: (-4.524978, -0.0466619, 0.00384923, 0.00104105, 4.71334e-06, 0.0, 0.0),
    12: (-50.0, 0.00585686, 0.00244221, -0.00220103, -0.000106522, 0.000122764, -1.18112e-05),
    13: (-4.286435, -0.0263594, 0.00369409, -0.000135587, -5.32157e-05, 6.83844e-06, -2.53079e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.1076, None),  # 1
    (2.11738, 0.266827, 1.565),
    (5.3512, 0.632352, None),
    (-70.376, 0.23, 1.65),
    (8.30937, 0.05, None),  # 5
    (7.33317, 0.704856, 1.565),
    (6.2655, 0.179753, None),
    (-71.3253, 0.832052, 1.565),
    (-3.00366, 0.05, None),
    (3.39743, 0.688338, 1.583),  # 10
    (-0.88643, 0.05, None),
    (-3.71543, 0.341582, 1.65),
    (0.86762, 0.7, None),
    (0.0, 0.2, 1.517),
    (0.0, 0.390114, None),  # 15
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
