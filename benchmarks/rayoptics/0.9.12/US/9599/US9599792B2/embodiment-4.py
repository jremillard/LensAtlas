"""Wide-angle lens, 6 elements, 3.218 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-5.870853, 0.0919791, -0.0398488, -0.00629274, -0.0349133, 0.0, 0.0),
    3: (-20.74361, 0.0066072, -0.0837284, 0.0826826, -0.174154, 0.0, 0.0),
    4: (50.0, -0.0679937, -0.0889973, 0.0529845, -0.112239, 0.0, 0.0),
    5: (7.452931, -0.132768, 0.0532721, -0.10768, 0.0428915, 0.0, 0.0),
    6: (50.0, -0.222686, -0.0084405, -0.0888121, -0.00170382, 0.0, 0.0),
    7: (50.0, -0.0616003, -0.0264727, -0.00850593, 0.011632, 0.0, 0.0),
    8: (-2.602814, 0.0446219, 0.00416821, 0.000330289, -0.000787274, 0.0, 0.0),
    9: (-1.542815, -0.041489, 0.00662048, -0.00112298, -0.000194574, 0.0, 0.0),
    10: (50.0, -0.035443, 0.0162186, -0.00360123, -0.000970983, 2.32477e-05, 5.99279e-05),
    11: (-5.580298, -0.00867806, -0.00461339, 0.000128808, 9.25381e-05, 4.16668e-05, -4.47434e-06),
    12: (-47.087275, -0.0523503, -0.00503832, -0.00655594, 0.00270248, 6.90199e-05, -8.55074e-05),
    13: (-4.805424, -0.0310136, 0.00286219, -0.000105944, -1.01905e-05, 6.94176e-07, -3.12665e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.1153, None),  # 1
    (1.9738, 0.3579, 1.565),
    (4.7567, 0.3462, None),
    (-13.6369, 0.4088, 1.565),
    (-3.8601, 0.1467, None),  # 5
    (-63.4776, 0.2805, 1.65),
    (-32.1708, 0.1825, None),
    (-1.5674, 0.7133, 1.565),
    (-1.877, 0.05, None),
    (-46.0136, 0.8931, 1.565),  # 10
    (-0.8905, 0.05, None),
    (9.5503, 0.4772, 1.583),
    (0.6935, 0.7, None),
    (0.0, 0.2, 1.517),
    (0.0, 0.3069, None),  # 15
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
