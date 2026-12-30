"""Wide-angle lens, 6 elements, 1.7 mm, f/1.94. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.084  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    1: (0.0, 0.12738, -0.09985, 0.057686, -0.02316, 0.006361, -0.00113, 0.000117, -5.4e-06),
    2: (-0.3795, 0.12178, -0.08387, -0.01063, 0.034734, -0.01599, 0.002281, 0.0, 0.0),
    3: (0.2138, -0.01062, 0.05378, -0.12373, 0.21404, -0.11629, 0.0, 0.0, 0.0),
    4: (6.6372, 0.061092, 0.027128, 0.12973, -0.08031, 0.18707, 0.0, 0.0, 0.0),
    6: (9.3748, -0.01478, -0.0217, -0.00125, -0.07103, 0.0, 0.0, 0.0, 0.0),
    7: (1.6145, -0.03451, 0.005506, 0.079167, -0.40056, 0.50998, 0.41476, -1.3778, 0.78425),
    8: (5.1264, -0.11862, -0.37257, 2.1056, -5.6047, 8.6436, -8.0673, 4.2118, -0.92737),
    9: (0.0, -0.04291, -0.57628, 1.9112, -3.2057, 3.27, -2.0232, 0.69719, -0.10254),
    10: (-71.1483, 0.061764, -0.5362, 1.1296, -1.4308, 1.1828, -0.60509, 0.1724, -0.02098),
    11: (0.309, -0.3171, 0.79555, -1.3322, 1.4883, -1.079, 0.48551, -0.12047, 0.012392),
    12: (-3.3479, -0.17773, -0.00091, 0.018697, 0.000922, -0.00516, 0.002111, -0.00036, 2.26e-05),
    13: (-2.3649, -0.21017, 0.099381, -0.03259, 0.006625, -0.00074, 3.07e-05, 1.49e-06, -1.4e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (81.5301, 0.2862, 1.55),  # 1
    (1.638, 0.7849, None),
    (1.592, 0.3209, 1.62),
    (2.2215, 0.4931, None),
    (0.0, 0.058, None),  # 5
    (3.9826, 0.6253, 1.55),
    (-1.6795, 0.3671, None),
    (-3.4217, 0.235, 1.68),
    (8.6031, 0.0698, None),
    (6.9368, 0.8699, 1.55),  # 10
    (-2.0088, 0.3551, None),
    (0.853, 0.3723, 1.64),
    (0.7265, 0.4135, None),
    (0.0, 0.11, 1.52),
    (0.0, 0.5789, None),  # 15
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
radius, thickness, index = ROWS[11]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[12][0], 0.0, None)], first=12))
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
print(json.dumps(out))
