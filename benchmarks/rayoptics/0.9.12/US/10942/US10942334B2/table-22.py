"""Miniature camera lens, 7 elements, 3.82 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.1076, -0.027, 0.13381, -0.47609, 1.0048, -1.348, 1.1376, -0.5851, 0.16553, -0.01957),
    2: (-14.5084, -0.06089, -4.5e-05, 0.14826, -0.46498, 0.81381, -0.89752, 0.6039, -0.2254, 0.035723),
    3: (-13.9417, -0.1337, 0.2491, -0.94772, 3.7054, -8.9618, 13.295, -11.864, 5.8601, -1.2288),
    4: (-7.9043, -0.07087, -0.09351, 1.3573, -6.4228, 19.222, -36.966, 44.062, -29.617, 8.6336),
    5: (99.0, -0.05595, -0.14029, 0.72036, -3.5267, 10.43, -19.359, 22.043, -14.172, 4.0089),
    6: (53.9205, -0.13976, -0.15729, 1.6681, -8.1718, 21.503, -33.904, 32.455, -17.436, 4.0322),
    7: (99.0, -0.30373, 0.57895, -1.9464, 4.0577, -5.6361, 4.8159, -1.5019, -0.86748, 0.59068),
    8: (-99.0, -0.1809, -0.2173, 2.5574, -9.4381, 18.761, -22.527, 16.492, -6.8388, 1.2376),
    9: (51.2127, -0.16898, -0.02892, 1.3734, -4.3093, 6.6017, -6.209, 3.963, -1.6668, 0.34116),
    10: (-78.7624, -0.18094, -0.11353, 0.75605, 1.2196, 0.59388, 0.49136, -0.73783, 0.33389, -0.05347),
    11: (44.5943, -0.00945, -0.25279, 0.30755, 0.11036, -0.85286, 1.0697, -0.64076, 0.19293, -0.02343),
    12: (-13.4666, -0.02057, -0.03717, 0.17938, -0.28558, 0.23254, -0.10782, 0.028998, -0.00423, 0.000261),
    13: (-1.3098, -0.30751, 0.34077, -0.31625, 0.23588, -0.11315, 0.033205, -0.0058, 0.000553, -2.2e-05),
    14: (-16.7446, -0.15369, 0.13093, -0.08918, 0.043295, -0.01442, 0.003154, -0.00043, 3.22e-05, -1e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.6681, 0.6789, 1.55),  # 1
    (6.47, 0.1377, None),
    (6.3252, 0.2346, 1.67),
    (4.1795, 0.2027, None),
    (130.2306, 0.458, 1.55),  # 5
    (-7.5496, 0.07, None),
    (-15.3798, 0.2631, 1.67),
    (-314.832, 0.1356, None),
    (-8.3601, 0.2662, 1.67),
    (-13.4416, 0.1553, None),  # 10
    (9.9106, 0.467, 1.55),
    (-1.7365, 0.359, None),
    (-3.0354, 0.3083, 1.54),
    (1.6296, 0.3026, None),
    (0.0, 0.11, 1.52),  # 15
    (0.0, 0.5554, None),  # 16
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
radius, thickness, index = ROWS[10]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[11][0], 0.0, None)], first=11))
radius, thickness, index = ROWS[12]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[13][0], 0.0, None)], first=13))
print(json.dumps(out))
