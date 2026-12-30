"""Lithography lens for 157 nm with four mirrors, 4 times smaller, NA 0.845. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 157.6  # nm
STOP = 40
EPD = 1.0  # no value depends on it
DISTANCE = 64.313122  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, 1.18332e-08, -9.01477e-14, 4.56579e-19, 5.00107e-24),
    19: (0.0, 3.62526e-08, -3.25425e-13, -7.15942e-18, 9.38233e-23),
    26: (0.0, 7.84516e-08, 1.32181e-12, 3.90546e-17, 1.94862e-21),
    34: (0.0, 7.7074e-08, 1.08454e-12, -1.41384e-17, -1.54327e-21),
    41: (0.0, -1.11168e-07, -4.59164e-12, -1.79391e-16, -6.27753e-21),
    46: (0.0, -8.06181e-08, 9.79363e-12, -4.32122e-16, 3.53438e-21),
    50: (0.0, 1.7155e-07, -5.06941e-12, 1.72612e-15, -9.07247e-20),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (633.3556, 29.362563, 1.56),  # 1
    (-297.41454, 217.631552, None),
    (-376.41908, -187.631552, "mirror"),
    (-1719.92425, 217.631552, "mirror"),
    (1020.41099, 44.070507, 1.56),  # 5
    (-406.99116, 1.0, None),
    (426.60624, 46.118329, 1.56),
    (-604.42303, 465.826853, None),
    (-401.62011, 20.0, 1.56),
    (-2157.31867, 6.871072, None),  # 10
    (-632.50781, -6.871072, "mirror"),
    (-2157.31867, -20.0, 1.56),
    (-401.62011, -401.565841, None),
    (163.07026, -20.0, 1.56),
    (512.54817, -14.261012, None),  # 15
    (296.41597, 14.261013, "mirror"),
    (512.54817, 20.0, 1.56),
    (163.07026, 458.436913, None),
    (8910.30168, 26.990021, 1.56),
    (-390.02333, 1.0, None),  # 20
    (154.6168, 27.437462, 1.56),
    (266.36618, 10.83848, None),
    (578.36195, 20.0, 1.56),
    (156.58391, 10.0, None),
    (200.15045, 20.0, 1.56),  # 25
    (355.24067, 10.0, None),
    (199.94207, 20.0, 1.56),
    (565.8799, 165.714184, None),
    (1057.1861, 20.0, 1.56),
    (132.35645, 30.141989, None),  # 30
    (-325.8957, 21.445301, 1.56),
    (-460.40857, 1.0, None),
    (180.42036, 25.0, 1.56),
    (290.73962, 15.607903, None),
    (153.52191, 54.725337, 1.56),  # 35
    (-377.47953, 10.0, None),
    (-596.7896, 16.523215, 1.56),
    (-292.8303, 4.261011, None),
    (-234.60209, 20.0, 1.56),
    (-317.15396, 19.987264, None),  # 40
    (-596.23286, 16.0, 1.56),
    (-10714.58691, 1.0, None),
    (201.1133, 20.217332, 1.56),
    (561.52434, 5.0, None),
    (161.81186, 41.142108, 1.56),  # 45
    (-311.48442, 7.344549, None),
    (-177.28368, 15.0, 1.56),
    (-264.46461, 1.0, None),
    (114.47887, 21.221832, 1.56),
    (284.7946, 1.0, None),  # 50
    (87.32352, 28.536749, 1.56),
    (301.26342, 4.0, None),
    (149.71418, 26.671264, 1.56),
    (1921.15947, 6.0, None),  # 54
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
        glass = ["REFL"] if index == "mirror" else [index] if index else []
        sm.add_surface([radius, thickness, *glass])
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = abs(magnification(lens))
out["image"] = focus(lens)
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
