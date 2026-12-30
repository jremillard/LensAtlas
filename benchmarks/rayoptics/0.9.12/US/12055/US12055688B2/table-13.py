"""Wide-angle lens, 5 elements, 3.24 mm, f/2.27. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20, A22, A24, A26, A28, A30
    1: (-0.3309, -0.032289, 0.22867, -3.0241, 20.072, -84.018, 220.3, -353.51, 317.54, -122.51, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (-99.0, -0.1605, 0.37914, -3.2083, 17.121, -61.822, 142.79, -199.73, 153.9, -50.352, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (80.0, -0.073246, 0.5866, -3.0264, 13.719, -45.684, 99.888, -131.45, 94.449, -28.741, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (6.9158, -0.014537, 0.46405, -1.4803, 5.1651, -16.172, 35.735, -49.092, 38.204, -12.893, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-40.8872, -0.38988, 3.4019, -51.464, 521.99, -3619.7, 17698.0, -62313.0, 159630.0, -297610.0, 399360.0, -375500.0, 234620.0, -87425.0, 14686.0),
    7: (-99.0, -0.18048, -0.19938, 3.4824, -30.114, 156.95, -543.4, 1309.4, -2245.5, 2757.3, -2404.8, 1453.6, -579.05, 136.94, -14.612),
    8: (17.8274, -0.059638, 0.091621, -1.8229, 11.92, -48.567, 132.16, -248.04, 328.07, -308.23, 204.28, -93.199, 27.813, -4.8817, 0.38177),
    9: (-1.1243, 0.21432, -0.76959, 2.9719, -9.4644, 21.217, -33.023, 36.122, -27.94, 15.264, -5.8278, 1.5164, -0.25546, 0.025043, -0.0010805),
    10: (44.7338, -0.063418, -0.29495, 0.39726, -0.15049, -0.10976, 0.175, -0.11266, 0.04489, -0.012078, 0.0022406, -0.00028333, 2.3365e-05, -1.1342e-06, 2.4607e-08),
    11: (-0.9619, -0.35833, 0.15245, 0.003803, -0.054486, 0.038131, -0.013761, 0.0025155, 9.8225e-06, -0.00012683, 3.3635e-05, -4.6762e-06, 3.8238e-07, -1.7424e-08, 3.4299e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.7217, 0.584, 1.55),  # 1
    (-32.5936, 0.102, None),
    (-22.2885, 0.21, 1.68),
    (5.5318, 0.1502, None),
    (0.0, 0.1354, None),  # 5
    (7.5738, 0.3497, 1.55),
    (5.725, 0.2882, None),
    (-9.0514, 0.7608, 1.55),
    (-1.0616, 0.444, None),
    (-100.0, 0.2991, 1.54),  # 10
    (1.1092, 0.3333, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.4584, None),  # 13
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
