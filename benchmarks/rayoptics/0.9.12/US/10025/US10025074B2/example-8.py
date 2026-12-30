"""Miniature camera lens, 6 elements, 4.178 mm, f/2.02. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    3: (-0.5615, 0.0, 0.00782788, 0.0, 0.0415851, 0.0, -0.123716, 0.0, 0.178572, 0.0, -0.127436, 0.0, 0.0323197, 0.0, 0.0),
    4: (0.0, 0.0, 0.00328777, 0.0, -0.0414812, 0.0, 0.132527, 0.0, -0.281633, 0.0, 0.228846, 0.0, -0.064163, 0.0, 0.0),
    5: (0.0, 0.0, 0.0247199, 0.0, -0.00907247, 0.0, -0.0149026, 0.0, 0.171077, 0.0, -0.431909, 0.0, 0.428592, 0.0, -0.144835),
    6: (-25.3593, 0.0, 0.0917159, 0.0, 0.0336735, 0.0, -0.38109, 0.0, 1.06788, 0.0, -1.44316, 0.0, 0.964755, 0.0, -0.239422),
    7: (-10.0, 0.0, -0.0452181, 0.0, 0.0383694, 0.0, -0.523294, 0.0, 1.25031, 0.0, -1.51333, 0.0, 0.829728, 0.0, -0.126167),
    8: (9.6285, 0.0, 0.00283851, 0.0, -0.170968, 0.0, 0.225624, 0.0, -0.416775, 0.0, 0.508244, 0.0, -0.342812, 0.0, 0.103982),
    9: (-13.7287, 0.0, 0.0488521, 0.0, -0.123984, 0.0, 0.0863768, 0.0, -0.0822991, 0.0, 0.0364883, 0.0, 0.00568986, 0.0, -0.00500536),
    10: (-8.8506, 0.0, 0.0712417, 0.0, -0.150701, 0.0, 0.165094, 0.0, -0.151478, 0.0, 0.0841593, 0.0, -0.023332, 0.0, 0.00247796),
    11: (-34.2345, -0.00981049, 0.0571051, -0.0261209, 0.0321568, -0.173771, 0.188033, -0.0626787, -0.00681704, 0.00220235, 0.00331918, -0.00312203, 0.000883868, 0.000409384, -0.000141035),
    12: (0.0, -0.00310512, -0.222757, 0.477912, -0.40316, 0.0811983, 0.0581263, 0.0167386, -0.0441491, 0.00791484, 0.00308625, 0.000445862, -4.48077e-05, -0.000380833, 9.088e-05),
    13: (-50.0, 0.110283, -0.491892, 0.219852, 0.000856624, 0.0060542, -0.00986168, -0.000271188, 0.0012505, -1.47993e-05, -0.000133238, 4.77924e-06, 9.32242e-06, 5.72835e-07, -5.29106e-07),
    14: (-9.1615, 0.189084, -0.364554, 0.113178, 0.101156, -0.078507, 0.0114718, 0.00245667, 0.000130494, -8.39541e-05, -0.000111912, -3.40277e-06, 1.30929e-05, -6.69492e-07, -2.60477e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.26, None),  # 1
    (0.0, -0.26, None),
    (1.7222, 0.703, 1.534),
    (21.4769, 0.03, None),
    (22.6809, 0.2, 1.65),  # 5
    (3.568, 0.282, None),
    (7.7248, 0.335, 1.534),
    (126.0159, 0.288, None),
    (-85.473, 0.4, 1.534),
    (-25.0, 0.343, None),  # 10
    (18.5789, 0.782, 1.534),
    (-8.1297, 0.375, None),
    (2.338, 0.49, 1.534),
    (1.0987, 0.525, None),
    (0.0, 0.115, 1.517),  # 15
    (0.0, 0.21, None),  # 16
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
radius, thickness, index = ROWS[4]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[12]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[13][0], 0.0, None)], first=13))
print(json.dumps(out))
