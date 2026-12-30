"""Miniature camera lens, 6 elements, 7.5 mm, f/2.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.38  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-1.726, 0.03389, -0.01178, 0.0345, -0.05491, 0.05526, -0.03495, 0.01348, -0.0029, 0.00026),
    2: (-6.202, -0.1059, 0.3568, -0.6566, 0.8226, -0.7042, 0.3969, -0.1398, 0.02781, -0.00238),
    3: (-12.81, -0.1463, 0.4043, -0.6865, 0.8183, -0.6284, 0.2706, -0.04208, -0.00881, 0.00301),
    4: (4.668, -0.08975, 0.2949, -0.9015, 2.376, -4.292, 5.166, -3.953, 1.732, -0.3289),
    5: (1.053, -0.1171, 0.3614, -1.111, 2.983, -5.374, 6.31, -4.695, 2.016, -0.3823),
    6: (-13.13, -0.1012, 0.3201, -1.006, 2.747, -4.97, 5.712, -4.051, 1.62, -0.2817),
    7: (-7.086, -0.31, 0.08096, 0.7476, -3.118, 7.309, -10.49, 8.995, -4.246, 0.8482),
    8: (-8.407, -0.2275, 0.2677, -0.1816, 0.1012, 0.05636, -0.185, 0.1626, -0.07265, 0.01466),
    9: (-12.58, -0.06822, 0.08695, -0.1756, 0.2248, -0.2067, 0.1319, -0.05105, 0.01034, -0.00081),
    10: (-12.31, -0.183, 0.1874, -0.2058, 0.08817, 0.02223, -0.03813, 0.01719, -0.00384, 0.00036),
    11: (-12.15, -0.2244, 0.1634, -0.243, 0.2727, -0.1687, 0.06348, -0.01544, 0.00232, -0.00016),
    12: (5.462, -0.09558, 0.03976, -0.1424, 0.2501, -0.2014, 0.08957, -0.02301, 0.00322, -0.00019),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.871, 1.238, 1.54),  # 1
    (-14.815, 0.03, None),
    (11.778, 0.23, 1.66),
    (3.686, 0.252, None),
    (7.96, 0.23, 1.64),  # 5
    (4.278, 1.152, None),
    (20.307, 0.325, 1.54),
    (2.528, 1.037, None),
    (-41.615, 0.597, 1.64),
    (996.0, 0.08, None),  # 10
    (377.713, 0.389, 1.54),
    (-18.083, 0.38, None),
    (0.0, 0.11, None),
    (0.0, 0.35, None),  # 14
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
