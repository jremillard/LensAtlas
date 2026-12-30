"""Miniature camera lens, 5 elements, 5.06 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.25  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.3359, -0.012415, -0.031692, 0.043873, 0.14817, -1.0312, 2.4188, -2.9301, 1.827, -0.46535),
    2: (-21.5824, -0.0081198, 0.14842, -1.1026, 5.5359, -16.964, 31.656, -34.511, 19.687, -4.3208),
    3: (-95.0, -0.034846, -0.24848, 4.2506, -27.584, 109.51, -276.69, 432.8, -382.62, 146.33),
    4: (0.4731, -0.035095, 0.9361, -9.4885, 73.118, -353.23, 1071.9, -1985.8, 2051.9, -905.87),
    5: (-2.7406, -0.13888, -0.056616, 0.75016, -2.0671, 3.4463, -3.6163, 2.3242, -0.83863, 0.13073),
    6: (-3.9776, -0.13042, -0.00061618, 0.26767, -0.48902, 0.55099, -0.39592, 0.17135, -0.041612, 0.0045851),
    7: (16.0983, 0.028995, -0.27386, 0.35809, -0.26198, 0.048403, 0.064426, -0.048694, 0.013401, -0.0013454),
    8: (9.5179, 0.2326, -0.63377, 0.81264, -0.70778, 0.42123, -0.16841, 0.043212, -0.0064142, 0.00041742),
    9: (-0.2097, 0.24695, -0.80229, 0.92194, -0.56984, 0.21398, -0.050424, 0.0073181, -0.00060008, 2.1334e-05),
    10: (9.1294, -0.050277, -0.20302, 0.24773, -0.13274, 0.040808, -0.0077047, 0.0008859, -5.6971e-05, 1.5665e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.3563, 0.6861, 1.55),  # 1
    (5.7618, 0.2661, None),
    (27.0134, 0.22, 1.67),
    (3.2622, 0.4574, None),
    (5.7111, 0.2534, 1.55),  # 5
    (6.2236, 0.7311, None),
    (13.6614, 0.6486, 1.67),
    (-9.7996, 0.3526, None),
    (-2.6423, 0.32, 1.54),
    (11.4358, 0.8848, None),  # 10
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
