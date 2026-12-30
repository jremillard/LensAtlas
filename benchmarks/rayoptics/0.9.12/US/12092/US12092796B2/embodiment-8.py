"""Miniature camera lens, 7 elements, 6.33 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.31  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (0.0044, -0.00742, 0.009821, -0.02839, 0.038966, -0.03184, 0.015629, -0.00456, 0.000729, -5e-05),
    3: (-58.5335, 0.040391, -0.07746, 0.24415, -0.38089, 0.3327, -0.17334, 0.053513, -0.00904, 0.000644),
    4: (8.8267, -0.01381, -0.12734, 0.49097, -0.83613, 0.82356, -0.49313, 0.17613, -0.0344, 0.002825),
    5: (0.5459, -0.06199, 0.20949, -0.65186, 1.1892, -1.3485, 1.009, -0.49036, 0.13969, -0.01746),
    6: (99.0, 0.07245, 0.28253, -0.97161, 1.9516, -2.5177, 2.0683, -1.0359, 0.28845, -0.03438),
    7: (-55.746, 0.14873, -0.13042, 0.82704, -1.595, 1.4364, -0.69254, 0.26387, -0.10999, 0.023838),
    8: (5.6406, 0.089626, -0.42428, 1.9881, -4.275, 5.0643, -3.4876, 1.3942, -0.30041, 0.027234),
    9: (-2.5094, -0.01009, -0.15891, 0.67469, -1.5014, 1.8954, -1.3778, 0.5239, -0.06491, -0.00845),
    10: (99.0, -0.1752, -0.00845, -0.47725, 1.8, -3.8131, 5.0739, -4.1425, 1.8835, -0.36119),
    11: (40.2594, -0.11361, 0.07676, -0.77858, 2.9678, -6.1847, 7.9064, -6.0792, 2.5769, -0.46203),
    12: (0.1234, 0.25155, -0.41984, 0.74885, -1.5129, 1.9543, -1.4593, 0.61851, -0.13808, 0.012602),
    13: (-31.3738, 0.077719, 0.17768, -0.41708, 0.2671, -0.01584, -0.06595, 0.036213, -0.00809, 0.000686),
    14: (-24.8401, -0.07181, 0.21726, -0.18217, 0.047342, 0.009895, -0.00859, 0.002025, -0.00021, 8.51e-06),
    15: (-89.9411, -0.14418, 0.16692, -0.17158, 0.12019, -0.05664, 0.016792, -0.00288, 0.000255, -8.7e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.9877, None),  # 1
    (1.9214, 1.2591, 1.55),
    (-10.5603, 0.03, None),
    (5.7414, 0.2, 1.67),
    (2.5366, 0.1527, None),  # 5
    (-110.6229, 0.209, 1.66),
    (-70.8838, 0.03, None),
    (3.7222, 0.5191, 1.55),
    (2.7237, 0.6189, None),
    (19.4037, 0.2, 1.61),  # 10
    (7.5292, 1.0448, None),
    (-1.9849, 0.2, 1.55),
    (-1.9942, 0.2413, None),
    (-1.7017, 0.6751, 1.67),
    (-4.9436, 0.03, None),  # 15
    (0.0, 0.12, 1.52),
    (0.0, 0.1, None),  # 17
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
radius, thickness, index = ROWS[13]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[14][0], 0.0, None)], first=14))
print(json.dumps(out))
