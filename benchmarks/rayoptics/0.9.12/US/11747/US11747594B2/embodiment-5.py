"""Miniature camera lens, 7 elements, 7.19 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.35  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.0513, -5.4174e-05, -0.002059, 0.0007498, 6.5877e-05, -0.0013847, 0.0),
    3: (-30.0, 0.0034421, -0.000676, -0.0005, 0.00025007, 0.00030584, -9.3768e-05),
    4: (25.0, 0.001694, 0.0049319, 0.0041844, 0.0017673, 4.0174e-05, 0.0),
    5: (4.0428, 0.0053185, 0.010915, 0.0065794, 0.0061565, 0.0062311, 0.0),
    6: (24.1223, -0.0027401, 0.0054339, 0.0034509, 0.0047565, 0.0073063, 0.0),
    7: (-30.0, -0.023215, -0.012576, -0.002242, 0.00056881, 0.0017216, 0.0),
    8: (6.1382, 0.017642, -0.038522, 0.0061014, 0.0094772, -0.019214, 0.0),
    9: (-22.4062, 0.024104, 0.0075953, 0.0016126, -0.00015292, -0.00084603, 0.0),
    10: (-16.0341, -0.029735, 0.0023258, 0.0005171, 5.4632e-05, -8.9734e-06, 0.0),
    11: (25.0, -0.010265, -0.002758, 0.0002982, 8.9328e-06, -3.5188e-05, 0.0),
    12: (-9.1254, 0.0037115, -0.000125, -9.99e-05, 4.5423e-05, -6.2004e-06, 0.0),
    13: (6.6903, 0.011612, -0.005537, 0.0014058, -0.00012717, 2.6762e-06, 0.0),
    14: (-10.2895, -0.0096305, 0.0004424, 0.0003537, -3.5823e-05, 4.3486e-07, 0.0),
    15: (11.0285, -0.014433, 0.0004143, 4.353e-05, -9.4622e-06, 1.3843e-06, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.5704, None),  # 1
    (1.6066, 0.8471, 1.55),
    (-40.9322, 0.02, None),
    (11.2325, 0.23, 1.67),
    (2.584, 0.4226, None),  # 5
    (7.594, 0.2654, 1.64),
    (10.5782, 0.6728, None),
    (-2.8334, 0.2, 1.55),
    (-4.6414, 0.6132, None),
    (-6.3444, 0.2, 1.55),  # 10
    (-31.5755, 0.5106, None),
    (-10.9916, 0.3387, 1.64),
    (-8.099, 0.3875, None),
    (-2.5762, 0.5871, 1.54),
    (-10.1669, 0.295, None),  # 15
    (0.0, 0.11, 1.52),
    (0.0, 0.3, None),  # 17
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
radius, thickness, index = ROWS[11]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[12][0], 0.0, None)], first=12))
radius, thickness, index = ROWS[3]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[4][0], 0.0, None)], first=4))
radius, thickness, index = ROWS[13]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[14][0], 0.0, None)], first=14))
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
print(json.dumps(out))
