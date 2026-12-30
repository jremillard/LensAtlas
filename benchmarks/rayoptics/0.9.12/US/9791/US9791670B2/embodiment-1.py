"""Wide-angle lens, 6 elements, 1 mm, f/2.15. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.049227, 0.31658, -0.81019, 0.78938, -0.35874, 0.063971, 0.0, 0.0),
    2: (-0.73854, 0.4467, -0.22742, -11.679, 28.169, -18.875, 0.0, 0.0),
    3: (0.24401, -0.011812, 1.2351, -16.029, 59.385, -72.674, 0.0, 0.0),
    4: (-2.6108, 1.5348, 4.4101, -44.695, 470.2, -964.17, 0.0, 0.0),
    6: (8.8144, 0.024989, -0.55532, 6.8535, -19.666, 0.0, 0.0, 0.0),
    7: (-3.0299, -1.263, 2.0216, -10.459, 20.715, 0.0, 0.0, 0.0),
    8: (0.39565, -0.5359, 0.79918, -1.4788, -3.2925, 0.0, 0.0, 0.0),
    9: (-0.89787, 2.7958, -16.443, 48.331, -75.388, 47.744, 0.0, 0.0),
    10: (-0.84168, 3.7728, -24.033, 76.076, -151.58, 177.35, -87.128, 0.0),
    11: (-36.612, -0.083013, -0.36156, 0.72435, -0.66294, 0.39845, -0.11724, 0.0),
    12: (-6.5044, -0.076512, 0.2911, -0.74546, 0.78278, -0.38651, 0.073004, 0.0),
    13: (30.359, 0.36772, -0.48043, 0.22581, -0.045073, 0.021856, -0.01602, 0.0033656),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.018, 0.255, 1.544),  # 1
    (0.553, 0.425, None),
    (0.995, 0.3, 1.633),
    (0.84, 0.256, None),
    (0.0, -0.026, None),  # 5
    (2.263, 0.472, 1.514),
    (-1.188, 0.104, None),
    (2.44, 0.64, 1.544),
    (-0.623, 0.095, None),
    (-0.645, 0.255, 1.633),  # 10
    (1.166, 0.082, None),
    (0.564, 0.636, 1.544),
    (83.034, 0.4, None),
    (0.0, 0.11, 1.517),
    (0.0, 0.205, None),  # 15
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
