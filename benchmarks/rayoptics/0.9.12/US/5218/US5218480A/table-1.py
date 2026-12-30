"""Wide-angle projection lens with a long back distance, 108.6 mm, F/3.68. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 11
EPD = 1.0  # no value depends on it
DISTANCE = 1242.039  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 1.4966e-06, -1.2247e-10, -3.4536e-14, 1.6546e-16, -8.7797e-20, 1.8616e-23),
    6: (0.0, -7.5901e-09, -6.1143e-10, 6.028e-12, 3.9748e-16, -1.112e-17, 1.3167e-20),
    16: (0.0, 5.4967e-07, 1.6532e-10, 1.3261e-13, -1.9777e-17, 8.8289e-21, -2.2085e-24),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (106.0349, 5.0, 1.49378),  # 1
    (34.6801, 16.7055, None),
    (65.9226, 15.3782, 1.62408),
    (-162.4377, 3.0, 1.74435),
    (47.3852, 2.9332, None),  # 5
    (38.7648, 11.0, 1.49378),
    (108.0509, 19.2033, None),
    (-135.8052, 12.0, 1.65222),
    (-22.9143, 2.0, 1.8108),
    (-85.7226, 1.0, None),  # 10
    (0.0, 21.8029, None),
    (-124.4576, 9.0, 1.51872),
    (-54.4326, 4.0, 1.81264),
    (-491.9398, 1.7144, None),
    (-214.1831, 10.0152, 1.49378),  # 15
    (-63.8143, 0.2, None),
    (-1344.129, 23.0473, 1.59142),
    (-60.7625, 250.0, None),
    (0.0, 7.5, 1.52458),
    (0.0, 0.0087, None),  # 20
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
