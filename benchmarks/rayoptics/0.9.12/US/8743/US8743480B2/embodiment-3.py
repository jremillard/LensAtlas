"""Wide-angle lens, 5 elements, 1.74 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.087  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-17.867, 0.04042, -0.0074473, -0.0001838, 0.0014708, -0.00050119, 6.143e-05, 0.0),
    2: (-14.319, 0.089781, -0.083315, 0.076879, -0.042216, 0.012715, -0.0014999, 0.0),
    3: (-13.226, 0.19807, -1.2968, 3.9702, -6.2798, 3.9352, 6.9211e-10, 0.0),
    4: (-20.0, -0.12426, 1.1205, -8.2112, 17.385, 3.9568, 1.6595e-09, 0.0),
    6: (-1.0, -0.092555, 0.64755, -11.413, 39.79, -66.614, 56.571, 0.0),
    7: (-7.11122, -1.3189, 3.0021, -5.8405, 6.0265, -3.2228, 0.84172, 0.0),
    8: (-2.7786, -1.5732, 6.4761, -13.283, 15.179, -8.4341, 1.5699, 0.0),
    9: (-0.54558, -0.39675, 2.475, -3.7665, 3.2984, -1.5429, 0.29261, 0.0),
    10: (-5.7957, 0.032715, -0.17802, 0.18732, -0.12695, 0.049531, -0.0098246, 0.00077459),
    11: (-0.73014, -0.11791, -0.095384, 0.14286, -0.096041, 0.034245, -0.0063834, 0.0004912),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-2.339, 0.536, 1.544),  # 1
    (-1.784, 0.312, None),
    (-2.552, 0.459, 1.544),
    (-2.247, -0.045, None),
    (0.0, 0.145, None),  # 5
    (41.021, 0.96, 1.544),
    (-0.811, 0.322, None),
    (-0.365, 0.257, 1.65),
    (-0.927, 0.108, None),
    (0.609, 0.523, 1.544),  # 10
    (1.353, 0.5, None),
    (0.0, 0.145, 1.517),
    (0.0, 0.334, None),  # 13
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
print(json.dumps(out))
