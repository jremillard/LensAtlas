"""Miniature camera lens, 5 elements, 3.02 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-1.2677, 0.097353, 1.0074, -7.7248, 38.79, -110.33, 163.83, -97.05),
    2: (-24.5399, 0.18095, -0.33139, -0.78232, 7.2783, -26.911, 40.538, -17.702),
    3: (100.0, -0.28979, 1.3222, -14.316, 75.042, -225.18, 335.04, -167.41),
    4: (100.0, -0.20468, -0.66591, 8.5841, -53.158, 174.44, -294.14, 209.61),
    5: (-400.0, -0.68513, 0.54802, 0.57675, -11.13, 36.277, -53.219, 28.67),
    6: (-1.1513, -0.67714, 0.99508, -1.89, 2.4715, -1.5768, 0.43782, -0.048033),
    7: (-3.2512, -0.21812, 0.21624, -0.27753, 0.14636, -0.018615, -0.0062078, 0.0013503),
    8: (-7.6453, -0.39352, 0.72179, -0.6508, 0.32096, -0.08851, 0.012707, -0.00073656),
    9: (-1.1698, 0.22105, -0.052882, 0.0060808, -0.00034482, 8.7561e-06, 4.9658e-08, 2.6372e-08),
    10: (100.0, 0.018697, -0.02661, 0.0063912, -0.00063345, 2.5448e-05, -9.4839e-07, -5.0732e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.025, 0.4542, 1.5),  # 1
    (2.6793, 0.2029, None),
    (-104.8794, 0.2181, 1.54),
    (-129.8826, 0.2676, None),
    (-93.4349, 0.2304, 1.64),  # 5
    (4.7341, 0.299, None),
    (3.1085, 0.6616, 1.54),
    (-1.1554, 0.2625, None),
    (-0.7483, 0.24, 1.54),
    (104.9499, 0.2053, None),  # 10
    (0.0, 0.21, 1.52),
    (0.0, 0.3336, None),  # 12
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
