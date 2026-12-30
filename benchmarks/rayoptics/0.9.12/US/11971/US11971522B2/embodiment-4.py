"""Miniature camera lens, 6 elements, 6.08 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.31  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (0.4421, -0.009349, -0.036196, 0.12064, -0.22522, 0.25293, -0.17765, 0.076469, -0.018524, 0.0019409),
    3: (99.0, -0.19266, 0.61942, -1.2058, 1.5754, -1.389, 0.81366, -0.303, 0.064826, -0.0060456),
    4: (-26.4405, -0.12226, 0.3068, -0.91032, 1.7616, -2.1348, 1.6293, -0.76642, 0.20409, -0.023616),
    5: (-3.1641, 0.16462, -0.23784, -0.88045, 3.7504, -6.502, 6.4634, -3.8507, 1.2838, -0.18411),
    6: (0.3792, 0.13859, -0.13025, -0.6862, 2.3862, -3.7588, 3.5466, -2.0736, 0.69485, -0.10145),
    7: (-21.612, 0.071653, -0.15298, 0.074639, 0.21847, -0.54481, 0.5899, -0.35516, 0.11436, -0.015276),
    8: (7.4154, 0.15881, -0.059749, -0.32684, -1.2005, 5.4682, -9.4387, 8.704, -4.2265, 0.84615),
    9: (-19.3453, -0.021842, 1.4921, -6.1066, 11.997, -14.609, 11.496, -5.6341, 1.5475, -0.1803),
    10: (19.0987, 0.27609, -0.2884, -0.36545, 0.58284, -0.050618, -0.3986, 0.35625, -0.14319, 0.02419),
    11: (91.6655, -0.27807, 0.64453, -1.5454, 2.3317, -2.2164, 1.3522, -0.52618, 0.12034, -0.012286),
    12: (-63.2884, -0.16721, -0.039015, 0.59769, -0.73043, 0.39942, -0.098818, 0.0033773, 0.0029451, -0.00039147),
    13: (20.7263, 0.019602, -0.4433, 1.2789, -1.969, 1.8458, -1.082, 0.38732, -0.077301, 0.006578),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.1, None),  # 1
    (2.0098, 0.8859, 1.53),
    (-17.462, 0.0682, None),
    (3.1104, 0.2, 1.61),
    (1.5731, 0.1593, None),  # 5
    (3.1552, 0.6865, 1.53),
    (2.8993, 1.2996, None),
    (-3.5032, 0.2331, 1.53),
    (-1.5002, 0.1293, None),
    (-6.2176, 0.3, 1.61),  # 10
    (-14.7306, 0.0693, None),
    (-4.3498, 0.2, 1.53),
    (7.655, 0.5542, None),
    (0.0, 0.21, 1.52),
    (0.0, 1.0047, None),  # 15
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
print(json.dumps(out))
