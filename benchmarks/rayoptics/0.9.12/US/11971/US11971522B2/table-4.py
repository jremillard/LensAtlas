"""Miniature camera lens, 6 elements, 6.18 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.31  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.4689, -0.0054933, -0.026665, 0.074853, -0.12747, 0.12624, -0.073498, 0.024037, -0.0038869, 0.00021536),
    2: (-99.0, -0.0069836, 0.014461, 0.0061249, -0.10389, 0.20573, -0.19443, 0.098895, -0.025964, 0.0027585),
    3: (-19.6319, -0.09433, 0.23599, -0.62211, 0.94868, -0.83945, 0.40518, -0.0818, -0.0052275, 0.0033002),
    4: (-3.9836, -0.068275, 0.50621, -1.7309, 3.4251, -4.2149, 3.2523, -1.5295, 0.40233, -0.045649),
    5: (-2.3107, -0.033549, 0.22641, -0.73015, 1.3639, -1.576, 1.1304, -0.48596, 0.11415, -0.011237),
    6: (-51.5894, 0.0048301, -0.037926, -0.0094547, 0.080483, -0.14163, 0.1446, -0.089219, 0.029731, -0.0040302),
    7: (5.8396, 0.11401, 0.10671, -1.4164, 3.0918, -4.4143, 4.243, -2.5593, 0.87069, -0.1265),
    8: (-15.6285, 0.26949, 0.060845, -1.9478, 4.2119, -5.4601, 4.9483, -2.9501, 1.0073, -0.14729),
    9: (14.3403, 0.43404, -1.0776, 1.9483, -3.2617, 3.7447, -2.5416, 0.94323, -0.16624, 0.0090052),
    10: (99.0, -0.30591, 0.42108, -0.3804, -0.016861, 0.34265, -0.31042, 0.13247, -0.028989, 0.0026719),
    11: (-4.419, -0.29328, 0.46379, -0.11625, -0.42474, 0.58048, -0.3494, 0.1135, -0.019388, 0.0013707),
    12: (-99.0, -0.13777, 0.24269, -0.20034, 0.083992, -0.017375, 0.0019578, -0.00034503, 7.8705e-05, -6.6536e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.1014, 0.7158, 1.53),  # 1
    (251.2571, 0.2098, None),
    (2.8518, 0.2, 1.61),
    (1.3042, 0.125, None),
    (2.169, 0.7894, 1.53),  # 5
    (5.0573, 1.3067, None),
    (-3.164, 0.2267, 1.53),
    (-1.4942, 0.0522, None),
    (-5.0918, 0.4189, 1.61),
    (-1000.0, 0.163, None),  # 10
    (-2.415, 0.2, 1.53),
    (-10.9553, 0.4672, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.9151, None),  # 14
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
