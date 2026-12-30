"""Miniature camera lens, 6 elements, 7.01 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.35  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.13782, 0.011137, -0.0080834, 0.019059, -0.016088, 0.0057825, 0.0),
    3: (-18.378, -0.00055895, 0.061599, -0.079476, 0.062299, -0.018987, 0.0),
    4: (-90.0, -0.073809, 0.17163, -0.14547, 0.10308, -0.038693, 0.0),
    5: (0.88154, -0.081994, 0.2486, -0.24903, 0.32442, -0.16464, 0.0069474),
    6: (-36.895, 0.071702, 0.062575, 0.0051898, 0.0075371, -0.026301, 0.0),
    7: (14.676, 0.071109, 0.066739, -0.12188, 0.15978, -0.09768, 0.0),
    8: (-26.168, -0.0075326, -0.0032116, -0.0031266, -0.00071286, 0.0, 0.0),
    9: (-17.283, 0.0072144, 0.0068522, 0.0013383, -0.0016455, 0.0, 0.0),
    10: (41.904, -0.011153, -0.06106, 0.033709, -0.0097092, 0.0015049, 0.0001004),
    11: (-29.068, -0.036939, -0.058077, 0.037283, -0.011937, 0.001414, 1.4015e-05),
    12: (-9.0207, -0.2333, 0.1824, -0.070186, 0.013185, -0.0009451, 2.0956e-06),
    13: (-0.93538, -0.15854, 0.13931, -0.054561, 0.011524, -0.0013406, 6.437e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.562, None),  # 1
    (1.693, 0.934, 1.544),
    (-4.689, 0.059, None),
    (-13.477, 0.308, 1.639),
    (4.074, 0.498, None),  # 5
    (-8.504, 0.24, 1.544),
    (4.31, 0.838, None),
    (3.085, 0.28, 1.65),
    (2.563, 0.79, None),
    (-9.83, 0.772, 1.65),  # 10
    (-1.932, 0.199, None),
    (-1.016, 0.3, 1.583),
    (-2.798, 0.3, None),
    (0.0, 0.238, 1.517),
    (0.0, 0.308, None),  # 15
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
