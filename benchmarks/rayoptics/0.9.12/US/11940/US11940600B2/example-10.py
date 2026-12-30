"""Wide-angle lens, 7 elements, 2.04 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.1  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-30.9127, 0.36716, -0.46682, 0.47599, -0.35434, 0.16915, -0.046054, 0.0054028, 0.0, 0.0),
    2: (-40.7711, 0.86839, -1.2017, 1.4201, -0.32149, -2.2809, 2.6798, -0.88043, 0.0, 0.0),
    3: (1.9208, 0.12628, -0.44996, 1.1014, -1.8227, 0.53925, 1.1073, -0.0053478, 0.0, 0.0),
    4: (-23.7675, 0.14471, -0.2305, 2.8554, -17.641, 70.352, -153.11, 158.97, 0.0, 0.0),
    6: (99.0, 0.04598, -1.6453, 29.076, -327.68, 2197.7, -8903.1, 20849.0, -25198.0, 11292.0),
    7: (4.5724, -0.79716, 6.2847, -45.66, 187.75, -406.18, 207.7, 1023.7, -2225.5, 1412.3),
    8: (-2.9444, -1.2168, 8.1806, -61.888, 298.69, -937.17, 1881.3, -2239.9, 1337.0, -246.35),
    9: (-46.2861, -0.67988, 3.4795, -15.608, 42.545, -63.648, 36.542, 28.803, -54.148, 22.933),
    10: (-31.3464, -0.30136, 2.3655, -11.694, 36.232, -71.636, 90.808, -71.472, 31.8, -6.1048),
    11: (7.335, 0.080031, -0.10598, -0.33405, 1.9037, -4.3289, 5.197, -3.2518, 0.88171, -0.037046),
    12: (-3.4804, -0.025505, 0.16409, -1.033, 3.6625, -7.3048, 8.6366, -5.9459, 2.1747, -0.32277),
    13: (-0.2267, -0.34458, 1.5863, -4.0549, 7.3254, -8.7499, 6.8313, -3.3361, 0.9179, -0.10804),
    14: (-8.0098, -0.25593, 0.1706, -0.043445, -0.11171, 0.17393, -0.12755, 0.051926, -0.010981, 0.00093287),
    15: (-3.1702, -0.17831, 0.15969, -0.10928, 0.052979, -0.017781, 0.0039941, -0.0005697, 4.6474e-05, -1.6478e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-2.2921, 0.2979, 1.54),  # 1
    (20.7641, 0.2857, None),
    (1.9726, 0.3823, 1.64),
    (5.1274, 0.1206, None),
    (0.0, 0.0287, None),  # 5
    (-8230.555, 0.54, 1.55),
    (-1.7797, 0.0244, None),
    (-6.7354, 0.24, 1.67),
    (3.8366, 0.024, None),
    (5.0884, 0.4685, 1.55),  # 10
    (-4.6235, 0.0631, None),
    (-4.9334, 0.6518, 1.55),
    (-1.4111, 0.2778, None),
    (1.044, 0.4581, 1.54),
    (0.6598, 0.5044, None),  # 15
    (0.0, 0.21, 1.52),
    (0.0, 0.4823, None),  # 17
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
