"""Miniature camera lens, 5 elements, 3.31 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-8.77105, 0.438208, -0.889115, 1.37276, -1.90471, 0.299002, 0.18933, 0.0),
    2: (-11.3116, -0.0453144, 0.0216, -0.674127, 1.48864, -2.49119, 1.4164, 0.0),
    4: (-3.74458, 0.0702633, 0.179622, -0.304547, -1.15662, 5.14232, -4.5167, 0.0),
    5: (3.55924e-15, -0.0716653, 0.0752481, 0.340572, -2.23739, 2.91541, -1.14526, 0.0),
    6: (-1.05604, -0.723848, 0.864379, -4.1633, 10.7077, -9.84271, 0.0, 0.0),
    7: (-27.0479, -0.530665, 1.01036, -3.25401, 7.90551, -9.77023, 6.63087, -2.13177),
    8: (-6.39098, -0.293797, 0.374082, -1.23422, 1.63687, -0.335134, -0.292172, 0.0),
    9: (-3.21139, -0.395754, 0.462806, -0.627331, 0.41472, -0.059552, 0.0, 0.0),
    10: (-26.0822, -0.292312, 0.14548, -0.0220558, -0.0367585, 0.0248943, -0.00386527, 0.0),
    11: (-7.72773, -0.218602, 0.156041, -0.0889911, 0.0307823, -0.00603298, 0.000500638, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.31085, 0.442, 1.514),  # 1
    (-4.0762, -0.02, None),
    (0.0, 0.1, None),
    (-2.446, 0.245, 1.64),
    (-10.101, 0.34, None),  # 5
    (-14.0617, 0.283, 1.633),
    (11.1894, 0.295, None),
    (-1.85574, 0.55, 1.53),
    (-0.76259, 0.255, None),
    (-7.2758, 0.413, 1.53),  # 10
    (1.09693, 0.6, None),
    (0.0, 0.2, 1.517),
    (0.0, 0.213, None),  # 13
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
