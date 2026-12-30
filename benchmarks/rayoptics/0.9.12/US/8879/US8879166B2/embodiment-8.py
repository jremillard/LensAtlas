"""Miniature camera lens, 6 elements, 3.9 mm, f/2.35. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-4.3332, 0.1118, -0.13192, 0.32994, -0.69104, 0.66606, -0.27813),
    2: (-1.0, -0.083187, -0.0036581, 0.17534, -0.5619, 0.7693, -0.41762),
    4: (2.7158, 0.11364, -0.081495, 0.19353, -0.4475, 0.71228, -0.44386),
    5: (-30.0, 0.05467, -0.032406, -0.058738, -0.010753, 0.15063, -0.17796),
    6: (2.4545, -0.32646, 0.042005, -0.29326, 0.34152, -0.17634, 0.0),
    7: (1.8379, -0.22102, -0.030011, 0.00095213, 0.052355, -0.036132, 0.0032777),
    8: (-13.445, -0.073879, -0.013353, 0.018859, 0.0016284, 0.0016956, 0.00031879),
    9: (-5.5511, -0.025795, -0.061606, -0.0085201, 0.0063402, 0.0062536, 0.0055733),
    10: (-4.0971, 0.14985, -0.0049813, -0.15785, 0.13346, -0.059309, 0.012086),
    11: (-4.0671, -0.025498, 0.14583, -0.10919, 0.033649, -0.0044796, 7.247e-05),
    12: (-1.0, -0.095503, -0.015234, 0.026629, -0.0077532, 0.00074988, 8.0095e-07),
    13: (-6.339, -0.067505, 0.022305, -0.0067871, 0.0014137, -0.00018027, 1.0392e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.646, 0.504, 1.544),  # 1
    (-194.035, -0.018, None),
    (0.0, 0.115, None),
    (-3.265, 0.24, 1.64),
    (-24.645, 0.118, None),  # 5
    (2.11, 0.234, 1.583),
    (1.877, 0.288, None),
    (14.575, 0.368, 1.544),
    (-13.599, 0.318, None),
    (-1.944, 0.411, 1.544),  # 10
    (-1.09, 0.238, None),
    (7.576, 0.706, 1.53),
    (1.283, 0.5, None),
    (0.0, 0.2, 1.517),
    (0.0, 0.561, None),  # 15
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
radius, thickness, index = ROWS[11]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[12][0], 0.0, None)], first=12))
print(json.dumps(out))
