"""Miniature camera lens, 6 elements, 3.06 mm, f/2.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-3.0649, 0.093427, 3.3806, -81.017, 1212.5, -12078.0, 83264.0, -406930.0, 1427600.0, -3600700.0),
    2: (8.3517, -0.040551, 0.44995, -13.846, 218.45, -2170.6, 14091.0, -60668.0, 170260.0, -286670.0),
    3: (-80.5631, -0.13637, 0.39428, -5.6206, 39.991, -194.56, 642.44, -1432.7, 2066.5, -1750.4),
    4: (0.0, 0.17093, -6.9503, 64.608, -370.01, 1032.4, 1260.0, -23464.0, 100630.0, -245050.0),
    5: (0.0, 0.34161, -5.837, 25.318, 112.41, -2615.6, 20005.0, -92026.0, 283830.0, -606980.0),
    6: (49.8187, 0.54891, -6.4279, 47.052, -251.31, 953.57, -2594.4, 5075.4, -7081.8, 6874.6),
    7: (-99.0, 0.23838, -5.795, 35.574, -139.82, 372.83, -690.29, 883.71, -758.44, 411.12),
    8: (0.0, 0.013462, -2.5614, 9.7996, -12.3, -42.555, 250.46, -640.19, 1031.8, -1130.2),
    9: (0.0, 0.093843, -0.78766, 0.34643, 4.6802, -13.446, 18.209, -14.519, 7.2052, -2.1793),
    10: (-1.0, 0.259, -0.52882, 0.91082, -3.0622, 11.207, -27.382, 44.544, -49.741, 38.658),
    11: (-98.9969, -0.10909, -0.34221, 1.032, -1.3846, 1.1219, -0.58856, 0.19854, -0.038211, 0.0013542),
    12: (-4.2495, -0.21139, 0.23808, -0.21567, 0.15899, -0.094724, 0.043998, -0.015519, 0.0040998, -0.00080248),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.3622, 0.3636, 1.55),  # 1
    (2.8463, 0.2959, None),
    (-25.3136, 0.3637, 1.55),
    (-3.6368, 0.04, None),
    (-6.8264, 0.215, 1.68),  # 5
    (-11.6163, 0.1196, None),
    (-20.6547, 0.215, 1.67),
    (7.2181, 0.2249, None),
    (-2.8959, 0.73, 1.55),
    (-0.808, 0.1912, None),  # 10
    (3.068, 0.4342, 1.54),
    (0.7263, 0.5817, None),
    (0.0, 0.2165, 1.52),
    (0.0, 0.3293, None),  # 14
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
