"""Wide-angle projection lens with even light, 93.6 mm, F/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 3
EPD = 1.0  # no value depends on it
DISTANCE = 3132.341  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -9.8921e-07, 6.0469e-09, -1.1276e-11, 1.2327e-14, -6.7167e-18, 1.4738e-21),
    2: (0.0, -2.5012e-06, 1.3191e-08, -3.8935e-11, 6.4219e-14, -5.2841e-17, 1.6907e-20),
    4: (0.0, 1.0921e-06, -7.8222e-09, 4.8498e-11, -1.3111e-13, 1.624e-16, -7.859e-20),
    5: (0.0, 1.3591e-07, 3.1442e-10, 7.8053e-14, -1.5857e-15, 1.6211e-18, -5.2465e-22),
    8: (0.0, 2.4968e-07, -5.4598e-11, -1.2156e-15, -1.5055e-18, 7.631e-22, -1.1056e-25),
    14: (0.0, -4.7229e-07, 2.994e-11, -9.8805e-16, 8.1948e-22, -8.3944e-23, 2.2156e-26),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (52.2005, 10.6801, 1.49378),  # 1
    (35.5523, 43.2199, None),
    (0.0, 19.6845, None),
    (-38.7611, 10.6801, 1.49378),
    (-98.3762, 0.3884, None),  # 5
    (-396.1563, 25.244, 1.74794),
    (-90.5061, 25.5692, None),
    (536.9179, 10.0, 1.49354),
    (-950.0001, 0.2, None),
    (326.7201, 37.0, 1.59142),  # 10
    (-105.1547, 6.7495, None),
    (-122.8178, 6.7965, 1.81264),
    (239.3103, 6.0, None),
    (191.4108, 26.0, 1.49354),
    (-121.3245, 0.3884, None),  # 15
    (126.8307, 25.0, 1.59142),
    (281.5348, 106.6943, None),
    (0.0, 7.5, 1.52458),
    (0.0, -0.0003, None),  # 19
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
