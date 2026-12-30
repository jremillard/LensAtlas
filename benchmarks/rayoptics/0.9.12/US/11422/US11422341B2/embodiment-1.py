"""Wide-angle lens, 6 elements, 2.2 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-95.0, 0.36722, -0.43604, 0.46589, -0.34827, 0.16723, -0.048026, 0.0057815, 0.0, 0.0),
    2: (-1.0431, 0.50595, -0.45232, 0.79386, -2.0812, 4.8699, -5.7621, 2.3492, 0.0, 0.0),
    3: (0.777, -0.031479, 0.13377, -1.2255, 4.4613, -8.136, 7.418, -2.6288, 0.0, 0.0),
    4: (2.8988, 0.035308, 0.27881, -2.2306, 14.586, -40.689, 49.143, -4.2352, 0.0, 0.0),
    5: (1.5501, 0.011999, -0.65388, 8.7212, -79.315, 453.43, -1672.7, 3847.9, -5002.8, 2793.1),
    6: (2.7743, -0.23562, -1.0619, 15.193, -101.08, 409.09, -1048.3, 1647.3, -1442.6, 537.21),
    7: (-8.4782, -0.53178, -1.0583, 14.986, -76.343, 239.57, -484.18, 609.77, -432.74, 131.76),
    8: (-14.6854, -0.15593, -1.6055, 9.9119, -31.187, 62.622, -81.216, 65.551, -29.911, 5.8969),
    9: (-95.0, 0.18523, -1.5927, 5.7147, -12.878, 19.231, -18.2, 10.078, -2.7793, 0.23477),
    10: (-0.1756, -0.16917, 0.70442, -1.4592, 2.0969, -1.8142, 0.72179, 0.11682, -0.19676, 0.045728),
    11: (-10.9634, -0.30276, -0.071933, 0.6183, -1.109, 1.1111, -0.69417, 0.26614, -0.056422, 0.0050108),
    12: (-3.345, -0.27347, 0.269, -0.20117, 0.10531, -0.037822, 0.0089966, -0.0013411, 0.00011234, -3.9868e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (500.0, 0.25, 1.54),  # 1
    (1.9039, 0.2334, None),
    (1.6669, 0.3801, 1.67),
    (2.0686, 0.2702, None),
    (3.3629, 0.5615, 1.55),  # 5
    (-1.8415, 0.1261, None),
    (-11.1904, 0.25, 1.67),
    (3.602, 0.0604, None),
    (18.1391, 0.9036, 1.55),
    (-1.277, 0.3541, None),  # 10
    (1.3658, 0.5139, 1.54),
    (0.7655, 0.5028, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.4941, None),  # 14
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
