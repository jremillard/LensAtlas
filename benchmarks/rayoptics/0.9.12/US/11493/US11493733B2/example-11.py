"""Camera lens, 8 elements, 4 mm, f/1.93. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.097, -0.00922, -0.00161, -0.0113, 0.01398, -0.01537, 0.007446, -0.00047, -0.00147, 0.000444),
    2: (-9.5276, -0.06802, -0.00781, 0.18093, -0.39788, 0.5269, -0.48015, 0.28706, -0.09989, 0.015178),
    3: (-6.9715, -0.06877, -0.06152, 0.30348, -0.18241, -0.60919, 1.583, -1.8014, 1.0909, -0.2804),
    4: (-1.5945, 0.11719, -0.54268, 0.29524, 3.0636, -11.56, 21.847, -24.555, 15.624, -4.2701),
    5: (-10.5676, 0.15221, -0.56155, 0.37652, 1.6866, -6.2806, 11.588, -13.401, 9.2781, -2.842),
    6: (-3.4234, 0.000755, -0.01517, -0.55678, 3.2082, -10.254, 20.493, -25.207, 17.389, -5.0803),
    7: (67.7174, -0.08414, 0.044821, -0.75973, 3.6118, -11.246, 22.262, -27.111, 18.417, -5.2379),
    8: (57.1242, -0.1374, 0.029382, -0.30494, 0.45214, -0.14253, -0.51236, 0.87871, -0.59594, 0.16338),
    9: (-99.0, -0.20454, 0.099659, 0.10635, -1.8961, 5.9034, -9.555, 8.7885, -4.3122, 0.85671),
    10: (39.4012, -0.20003, 0.16143, 0.16255, -1.3898, 3.2128, -4.0182, 2.8634, -1.0994, 0.1778),
    11: (76.2637, -0.13437, -0.15542, 1.2703, -3.489, 5.4241, -5.0946, 2.8155, -0.83535, 0.1022),
    12: (98.5017, -0.09727, -0.41468, 1.6538, -3.3116, 4.0135, -3.044, 1.409, -0.36208, 0.039422),
    13: (34.0865, 0.007121, -0.45609, 1.1655, -1.7919, 1.7355, -1.0884, 0.42773, -0.09561, 0.009329),
    14: (-10.1296, 0.023807, -0.1118, 0.15723, -0.11233, 0.037172, -0.00043, -0.00334, 0.000886, -7.4e-05),
    15: (-1.0522, -0.26466, 0.23526, -0.17101, 0.10645, -0.04215, 0.009669, -0.0012, 6.74e-05, -7.3e-07),
    16: (-12.9506, -0.14714, 0.11724, -0.07187, 0.031221, -0.00943, 0.001908, -0.00025, 1.83e-05, -6e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.8234, 0.6684, 1.55),  # 1
    (10.3269, 0.1202, None),
    (7.3621, 0.23, 1.67),
    (5.6968, 0.04, None),
    (5.0067, 0.23, 1.67),  # 5
    (3.1652, 0.2011, None),
    (8.6783, 0.4254, 1.55),
    (-10.3601, 0.1354, None),
    (289.9099, 0.2492, 1.67),
    (9.1444, 0.1476, None),  # 10
    (-35.0143, 0.3073, 1.67),
    (-33.9758, 0.1309, None),
    (10.8803, 0.4824, 1.55),
    (-1.8716, 0.3236, None),
    (-3.4909, 0.2907, 1.54),  # 15
    (1.5974, 0.2575, None),
    (0.0, 0.11, 1.52),
    (0.0, 0.5103, None),  # 18
]


def build(table, distance=1e10):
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
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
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
print(json.dumps(out))
