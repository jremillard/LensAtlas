"""Wide-angle lens, 5 elements, 2.12 mm, f/2.15. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-1.0, 0.12912, -0.047877, 0.040942, -0.0091723, -0.00089965, 0.0026915, 0.0),
    2: (-28.871, 0.23923, -0.17718, 0.19303, 0.058565, -0.13972, 0.045797, 0.0),
    4: (-33.063, -0.087322, -0.27961, 1.3835, -6.8295, 0.0, 0.0, 0.0),
    5: (50.0, -2.6886, 9.0136, -19.549, 23.215, -14.381, 0.0, 0.0),
    6: (-66.561, -1.916, 4.6498, -6.4659, 3.8288, -2.2262, 3.298, 0.0),
    7: (11.974, -0.24148, -0.58156, 2.3682, -3.5671, 2.4531, -0.63835, 0.0),
    8: (-76.55, -0.023226, -0.41066, 1.6385, -2.381, 1.6232, -0.42683, 0.0),
    9: (-2.4305, 0.03078, -0.72879, 1.5394, -1.6084, 0.85506, -0.17403, 0.0),
    10: (-21.86, -0.072591, -0.18415, 0.43472, -0.46549, 0.24888, -0.065704, 0.0069194),
    11: (-4.4814, -0.19785, 0.18682, -0.12962, 0.051982, -0.012037, 0.0015261, -8.5126e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (9.854, 0.442, 1.639),  # 1
    (14.987, 0.451, None),
    (0.0, 0.06, None),
    (-28.886, 0.478, 1.544),
    (-41.5, 0.03, None),  # 5
    (2.392, 0.419, 1.639),
    (4.064, 0.075, None),
    (-4.251, 1.16, 1.544),
    (-0.572, 0.074, None),
    (1.361, 0.31, 1.639),  # 10
    (0.485, 0.7, None),
    (0.0, 0.175, 1.517),
    (0.0, 0.423, None),  # 13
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
