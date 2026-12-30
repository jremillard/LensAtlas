"""Miniature camera lens, 5 elements, 3.71 mm, f/2.77. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (-15.29298, -0.1691171, 2.511506, -3.555549, -16.81275, 87.42735, -132.6004, -52.47392, 337.8927, -292.9798, 383.5202, -1089.109, 1031.921, 48.8498, -324.4603),
    2: (-74.38975, -0.09817065, 0.4993268, -1.326233, -6.446679, 37.18106, -49.48886, -68.9185, 227.1706, -117.4084, -79.99527, -47.73473, 108.0452, 123.4629, -131.1778),
    3: (-92.40753, 0.1557326, -1.316728, 3.352201, -2.531643, -1.171311, -10.23201, 34.38297, 10.27583, -122.3755, 109.5659, 51.6976, -126.5922, 69.87249, -15.65488),
    4: (12.37596, 0.03169476, -0.3202359, 0.3845925, 0.3745745, 2.793346, -5.462055, -8.603456, 21.80813, 13.87956, -43.75306, 8.487431, -4.663022, 47.78534, -34.13676),
    5: (-100.99943, -0.03729098, 0.02093771, -2.951615, 10.16378, -8.248252, -35.32242, 102.7535, -68.09635, -74.99386, 57.28066, 164.4798, -214.3605, 56.06476, 13.43935),
    6: (-100.82478, 0.0638203, -0.6897413, 0.7305159, 0.1197027, -0.5774987, -3.862048, 8.716055, -1.008508, -8.204278, -0.3757106, 9.08839, -2.552009, -2.166376, 0.6918403),
    7: (-74.86119, -0.1464893, 0.009031079, -1.122002, 2.361511, -0.9969995, -5.39963, 6.113081, 4.374705, -9.936204, 6.932777, -12.70705, 16.10731, -7.333895, 0.8757862),
    8: (-15.31328, -0.5168957, -0.1065433, 1.044626, -0.4974989, -1.977479, 1.716226, 1.914953, -2.286005, -1.033721, 2.058561, -0.7467356, 0.1099134, -0.08575535, 0.03053327),
    9: (-16.52642, -0.1606535, -0.8684307, 1.444579, -3.716448, 8.353244, -9.5579, 5.215779, -0.2560806, -1.673113, 1.312318, -0.5321459, 0.124323, -0.01507318, 0.0006532766),
    10: (-4.444538, 0.003577416, -1.104742, 1.310844, -0.0670498, -0.6497987, 0.1140978, 0.3457807, -0.1781496, -0.02753342, 0.02954872, -2.913918e-05, -0.0004114287, -0.00119863, 0.0003026145),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.1697, 0.4418, 1.533914),  # 1
    (14.1588, 0.0999, None),
    (-4.2168, 0.35, 1.633506),
    (43.4268, 0.1489, None),
    (5.128, 0.3998, 1.533914),  # 5
    (10.61, 0.5533, None),
    (20.4465, 0.5, 1.633506),
    (1.3336, 0.1227, None),
    (0.9896, 0.4502, 1.533914),
    (1.296, 0.4, None),  # 10
    (0.0, 0.1, 1.51633),
    (0.0, 0.303481, None),  # 12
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
print(json.dumps(out))
