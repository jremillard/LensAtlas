"""Wide-angle lens, 5 elements, 0.916 mm, f/2.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.046  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    4: (-5.3385, 0.025335, -0.0070095, 0.00032252, 0.0002363, -5.9518e-05, 6.0128e-06, -2.3539e-07),
    5: (-4.4212, 0.29664, -0.24729, 0.24551, -0.18543, 0.082815, -0.018832, 0.0016342),
    8: (-1.0122, -0.013115, 0.035738, -0.13924, 0.20801, -0.15125, 0.057395, -0.0083677),
    9: (-0.69839, 0.11546, -0.32478, 0.59919, -0.89274, 0.96251, -0.60045, 0.1352),
    10: (-0.69839, 0.11546, -0.32478, 0.59919, -0.89274, 0.96251, -0.60045, 0.1352),
    11: (-1.9614, 0.048855, -0.050578, 0.15968, -0.18588, 0.10371, -0.028589, 0.0031232),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -7.432, None),  # 1
    (9.402, 1.0, 1.8557),
    (2.799, 2.06, None),
    (-10.92, 0.7, 1.544),
    (1.213, 1.5, None),  # 5
    (2.526, 2.01, 1.7913),
    (-35.06, 0.06, None),
    (1.958, 0.7, 1.6613),
    (0.771, 0.0, None),
    (0.771, 1.417, 1.544),  # 10
    (-2.307, 0.5, None),
    (0.0, 0.4, 1.5233),
    (0.0, 0.3, None),
    (0.0, 0.4, 1.5168),
    (0.0, 0.404, None),  # 15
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
