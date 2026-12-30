"""Projection zoom lens with an image inside, 20 elements, 4.45 to 4.46 mm, f/2.39. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 28  # not given in the patent
EPD = 0.22  # no value depends on it

POSITIONS = {  # d10, d12, d14
    1: (2.155, 9.372, 23.849),
    2: (2.182, 9.239, 23.955),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    1: (-1.308365999, 0.009155466703, -0.0006392135081, -2.137330555e-06, 2.800283533e-06, -1.01941489e-07, -4.710968212e-09, 3.370217708e-10, 2.222022239e-12, -5.222399228e-13, 3.809755149e-15, 4.537182764e-16, -6.674942238e-18, -2.260924546e-19, 4.438254031e-21, 6.032229619e-23, -1.414696113e-24, -6.672883011e-27, 1.790687903e-28),
    2: (-5.10855926, 0.008838385815, -0.0008031724111, 2.80473266e-05, -1.763200831e-06, 4.134948991e-07, -2.99133429e-08, -1.108292021e-10, 8.96633774e-11, -1.921684539e-12, -1.149939854e-13, 3.929728234e-15, 9.246969889e-17, -4.827038933e-18, 3.471417787e-21, 1.590139756e-21, 9.778044922e-24, -8.801998355e-25, 8.084288032e-27),
    23: (0.0, 4.211483997e-19, -6.067090453e-07, 2.048593964e-07, 1.737837721e-07, -4.084711136e-08, 5.138832542e-09, -3.83454898e-10, 1.648329809e-11, -2.936197599e-13, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    24: (0.0, -9.859163287e-20, -3.099309164e-06, 2.291297112e-07, -1.36146056e-08, 1.688049062e-08, -3.323078899e-09, 2.792399206e-10, -1.06964768e-11, 1.701687087e-13, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d10, d12, d14):
    """Surfaces 1 to 38: radius (0 is flat), thickness, index."""
    return [
        (-9.6231, 2.353, 1.53158),  # 1
        (-14.6494, 18.151, None),
        (29.3157, 1.388, 1.83481),
        (15.105, 4.234, None),
        (22.1596, 0.851, 1.90366),  # 5
        (11.1209, 7.386, None),
        (-59.7034, 1.986, 1.5168),
        (-30.5005, 0.675, None),
        (-23.5865, 1.856, 1.6779),
        (23.9225, d10, None),  # 10
        (269.7647, 7.928, 1.71736),
        (-36.0642, d12, None),
        (41.8684, 10.052, 1.8061),
        (-57.0989, d14, None),
        (-879.1901, 4.733, 1.6779),  # 15
        (-13.5051, 0.567, 1.80518),
        (25.6503, 6.304, 1.497),
        (-23.6332, 2.4, None),
        (-8588.0665, 3.403, 1.80809),
        (-66.9352, 1.977, None),  # 20
        (47.9774, 3.929, 1.59282),
        (-227.9738, 50.314, None),
        (-793.1999, 4.253, 1.80625),
        (-71.4167, 41.398, None),
        (145.341, 6.237, 1.54072),  # 25
        (-25.5094, 1.135, 1.8061),
        (-42.1856, 35.719, None),
        (43.1068, 0.9, 1.84666),
        (34.8842, 9.8, None),
        (-48.3806, 0.707, 1.8),  # 30
        (37.4608, 4.213, 1.497),
        (-45.2521, 0.113, None),
        (47.2061, 7.657, 1.497),
        (-50.5951, 17.691, None),
        (53.526, 2.673, 1.89286),  # 35
        (554.8675, 12.786, None),
        (0.0, 49.915, 1.51633),
        (0.0, 0.0, None),  # 38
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = abs(focal_length(lens))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = abs(focal_length(lens))
print(json.dumps(out))
