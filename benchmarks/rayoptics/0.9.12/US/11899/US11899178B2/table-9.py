"""Miniature camera lens, 6 elements, 8.92 mm, f/1.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.46  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, -0.00057326, -0.00013515, 0.00014042, -9.4601e-05, 3.9936e-05, -1.1465e-05, 2.32e-06, -3.3725e-07, 3.5403e-08),
    2: (0.0, 0.0086025, -0.0030255, -0.0010431, 0.0012777, -0.00057006, 0.00015677, -2.9589e-05, 3.987e-06, -3.8843e-07),
    3: (0.0, 0.013916, -0.0022001, -0.0028549, 0.0021634, -0.00075007, 0.00014214, -1.0637e-05, -1.5992e-06, 5.678e-07),
    4: (0.0, 0.013839, 0.0031972, -0.008112, 0.002727, 0.0015106, -0.0018695, 0.00090712, -0.00027036, 5.4398e-05),
    5: (0.0, 0.007342, 0.0032563, -0.0062558, 0.0012052, 0.0023578, -0.0022712, 0.0010655, -0.00031787, 6.4679e-05),
    6: (0.0, 0.0010814, 0.0009583, -0.0015421, 0.001288, -0.00076514, 0.00032789, -0.00010121, 2.2416e-05, -3.5177e-06),
    7: (0.0, -0.026803, 0.006024, -0.0013388, -0.0010346, 0.0025472, -0.0026141, 0.0016883, -0.00074539, 0.00023095),
    8: (0.0, -0.039389, 0.0065786, 0.0025898, -0.016867, 0.034014, -0.042607, 0.036216, -0.021604, 0.0091461),
    9: (0.0, -0.011648, 0.0021511, -0.015631, 0.041295, -0.072566, 0.086752, -0.072639, 0.043279, -0.018429),
    10: (0.0, -0.023824, 0.0096119, -0.0059687, 0.0056565, -0.00592, 0.0048045, -0.0028314, 0.0012077, -0.00037274),
    11: (0.0, -0.042656, 0.015473, -0.0022813, -0.0018997, 0.0031308, -0.0028457, 0.0017753, -0.00078306, 0.00024669),
    12: (0.0, -0.036921, 0.0086617, -0.0010475, -0.00090448, 0.00094519, -0.00056821, 0.00024976, -8.1903e-05, 1.969e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (4.692, 1.7387, 1.54),  # 1
    (10.3024, 0.1231, None),
    (5.2292, 0.5165, 1.68),
    (3.7735, 0.0946, None),
    (3.7009, 1.7284, 1.54),  # 5
    (-91.25, 0.6192, None),
    (4.867, 0.5038, 1.67),
    (2.2213, 1.5925, None),
    (84.9324, 1.2, 1.68),
    (-5.0503, 0.402, None),  # 10
    (-29.3611, 1.2988, 1.68),
    (5.1927, 0.3889, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.3029, None),  # 14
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
