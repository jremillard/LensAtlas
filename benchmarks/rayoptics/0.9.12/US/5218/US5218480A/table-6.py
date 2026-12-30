"""Wide-angle projection lens with a long back distance, 40.5 mm, F/2.87. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 13
EPD = 1.0  # no value depends on it
DISTANCE = 809.2232  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 7.8755e-07, 1.8026e-12, -1.3107e-13, 8.1066e-17, -1.9327e-20, 1.8622e-24),
    4: (0.0, 1.9799e-07, -5.4141e-10, 2.5665e-13, 1.765e-16, 1.0338e-19, -3.0784e-22),
    5: (0.0, 1.2025e-06, 7.1844e-10, 5.1745e-13, 3.9564e-16, 2.1664e-19, -3.0784e-22),
    18: (0.0, 1.6304e-06, 4.2299e-10, 6.0173e-13, -2.6955e-16, -1.3124e-19, 8.254e-23),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (122.2828, 7.0, 1.49354),  # 1
    (42.2151, 30.883, None),
    (111.8497, 6.0, 1.49354),
    (46.1144, 27.3549, None),
    (245.3543, 10.0, 1.49354),  # 5
    (-148.5418, 16.0, None),
    (-336.6699, 2.5, 1.8108),
    (18.6212, 15.0, 1.81264),
    (62.8765, 1.0, None),
    (70.113, 14.0, 1.57829),  # 10
    (-23.7888, 2.0, 1.8108),
    (-206.8242, 23.1, None),
    (0.0, -4.3878, None),
    (490.3304, 15.0, 1.51872),
    (-39.3481, 3.5, 1.81264),  # 15
    (-1039.843, 4.2183, None),
    (-118.0, 7.0, 1.49354),
    (-63.3925, 0.2, None),
    (-1029.789, 18.9556, 1.51872),
    (-57.1428, 0.0, None),  # 20
    (-177.7165, 18.147, 1.51872),
    (-61.2271, 170.0, None),
    (0.0, 3.5, 1.51872),
    (0.0, -0.0229, None),  # 24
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
