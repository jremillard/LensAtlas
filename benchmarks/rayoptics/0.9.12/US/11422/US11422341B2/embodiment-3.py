"""Wide-angle lens, 6 elements, 2.23 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-95.0, 0.37901, -0.42049, 0.44542, -0.32981, 0.15751, -0.043722, 0.0048931, 0.0, 0.0),
    2: (-45.2791, 1.1216, -2.6262, 7.8254, -17.468, 26.036, -21.925, 7.5254, 0.0, 0.0),
    3: (-3.141, 0.10072, 0.046248, -1.2395, 5.106, -11.441, 12.426, -5.0807, 0.0, 0.0),
    4: (-3.5894, 0.12912, 0.50238, -6.2238, 40.385, -141.36, 252.29, -172.44, 0.0, 0.0),
    5: (-21.9071, 0.13298, -0.83262, 11.151, -106.58, 619.2, -2225.4, 4820.8, -5765.8, 2918.0),
    6: (3.3291, -0.1859, -0.25461, 5.6782, -34.095, 117.34, -250.34, 326.06, -235.19, 71.191),
    7: (-95.0, -0.60968, 0.33428, 1.48, -5.9117, 6.0172, 12.077, -40.617, 44.774, -18.246),
    8: (-42.3115, -0.16719, -0.4752, 3.1298, -7.946, 11.456, -9.286, 3.4428, 0.084525, -0.3074),
    9: (-93.9, 0.11287, -0.59687, 1.6643, -1.9004, -0.68523, 4.8003, -5.9318, 3.2886, -0.71468),
    10: (-0.3851, -0.23476, 0.8775, -1.7985, 2.3849, -1.7284, 0.33206, 0.43312, -0.30669, 0.059863),
    11: (-11.6412, -0.34104, 0.0011131, 0.66305, -1.4411, 1.6493, -1.1394, 0.46863, -0.10431, 0.0096095),
    12: (-3.5641, -0.26838, 0.27306, -0.21069, 0.11319, -0.041259, 0.0098069, -0.0014364, 0.00011592, -3.85e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1000.0, 0.2525, 1.54),  # 1
    (2.0721, 0.3029, None),
    (1.5663, 0.324, 1.67),
    (1.7915, 0.272, None),
    (3.1313, 0.5718, 1.55),  # 5
    (-1.7331, 0.1479, None),
    (154.2041, 0.25, 1.67),
    (3.3935, 0.0891, None),
    (-8.9201, 0.8758, 1.55),
    (-1.257, 0.3025, None),  # 10
    (1.3477, 0.5061, 1.54),
    (0.756, 0.4395, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.5544, None),  # 14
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
radius, thickness, index = ROWS[10]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[11][0], 0.0, None)], first=11))
print(json.dumps(out))
