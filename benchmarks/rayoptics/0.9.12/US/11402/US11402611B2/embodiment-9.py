"""Miniature camera lens, 5 elements, 3.46 mm, f/1.93. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-7.141, 0.25612, -0.35916, 0.4385, -0.53613, 0.49658, -0.36935, 0.13966, 0.0, 0.0),
    2: (-8.3499, 0.084419, -0.13685, -0.29156, 1.0233, -1.7578, 1.4816, -0.44974, 0.0, 0.0),
    3: (-16.2309, 0.086596, -0.22438, -0.042235, 0.61738, -1.6399, 1.9093, -0.74564, 0.0, 0.0),
    4: (-87.6338, -0.14457, -0.0078704, 0.29381, -0.90874, 1.171, -0.62341, 0.10094, 0.0, 0.0),
    5: (10.6492, -0.10725, 0.015467, 0.13955, -0.061606, -0.40483, 0.64526, -0.32315, 0.0, 0.0),
    6: (-11.4374, 0.14605, -0.26731, 0.65864, -1.0551, 1.0787, -0.64786, 0.16378, 0.0, 0.0),
    7: (13.3405, 0.1321, -0.25294, -0.10675, 1.3802, -3.5151, 4.6635, -3.4796, 1.3533, -0.21069),
    8: (-99.0, -0.15475, 0.39676, -0.60362, 0.53038, -0.29308, 0.10186, -0.02127, 0.0023894, -0.00010822),
    9: (-4.8871, -0.35559, 0.35938, -0.31576, 0.18717, -0.068207, 0.015271, -0.0020618, 0.00015466, -4.9648e-06),
    10: (-2.1625, -0.33079, 0.28664, -0.19011, 0.08849, -0.028338, 0.006055, -0.00081338, 6.1526e-05, -1.9877e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.4394, 0.3713, 1.54),  # 1
    (1.8621, 0.2607, None),
    (2.3402, 0.5548, 1.54),
    (-11.5934, 0.0301, None),
    (4.0494, 0.2201, 1.66),  # 5
    (2.3104, 0.5332, None),
    (-6.7193, 0.7136, 1.64),
    (-5.9244, 0.03, None),
    (1.3168, 0.4565, 1.54),
    (1.0005, 0.4928, None),  # 10
    (0.0, 0.21, 1.52),
    (0.0, 0.4069, None),  # 12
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
radius, thickness, index = ROWS[4]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[6]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[8]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
print(json.dumps(out))
