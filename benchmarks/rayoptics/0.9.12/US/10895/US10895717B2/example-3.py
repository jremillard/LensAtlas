"""Projection zoom lens with an image inside, 19 elements, 4.42 to 4.45 mm, f/2.39. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 27  # not given in the patent
EPD = 0.22  # no value depends on it

POSITIONS = {  # d12, d14, d16
    1: (1.697, 13.869, 25.85),
    2: (1.745, 13.622, 26.049),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    1: (-1.411871027, 0.006836874005, -0.0004109223304, -2.580352493e-06, 1.383906854e-06, -3.993381588e-08, -1.775471962e-09, 1.049869331e-10, 6.030269592e-13, -1.258705613e-13, 9.226682307e-16, 8.393405223e-17, -1.206003154e-18, -3.197033144e-20, 6.132412541e-22, 6.500507867e-24, -1.501311023e-25, -5.464761742e-28, 1.461755983e-29),
    2: (-4.817354407, 0.006669162733, -0.0004629088389, 5.349887682e-06, -4.906317383e-07, 1.505629429e-07, -7.790435595e-09, -9.151464613e-11, 1.607999766e-11, -1.651112241e-13, -1.473715168e-14, 2.803983688e-16, 8.830067249e-18, -2.642248588e-19, -7.443563797e-22, 5.405452697e-23, 7.37690522e-25, -2.53094045e-26, 1.546392104e-28),
    3: (-0.006473988, -0.001620385719, -1.529225278e-05, 9.521796638e-06, -1.168596988e-08, -2.55107837e-08, 1.342666424e-10, 3.871756327e-11, -2.759806176e-13, -3.580800608e-14, 2.886079082e-16, 2.052121636e-17, -1.746844665e-19, -7.09636077e-21, 6.17565717e-23, 1.353537404e-24, -1.184022377e-26, -1.091724779e-28, 9.512773779e-31),
    4: (-11.54286711, -0.00252026792, 0.0002475147979, 4.714794862e-06, -1.000157678e-06, 8.980484567e-09, 2.409848958e-09, -4.27076336e-11, -3.569070227e-12, 6.634677372e-14, 3.351912654e-15, -5.473236426e-17, -2.002888448e-18, 2.551350526e-20, 7.378239162e-22, -6.336737692e-24, -1.527609073e-25, 6.520511677e-28, 1.35990139e-29),
}  # fmt: skip


def rows(d12, d14, d16):
    """Surfaces 1 to 36: radius (0 is flat), thickness, index."""
    return [
        (-10.0994, 2.7, 1.53158),  # 1
        (-28.4069, 5.554, None),
        (31.7067, 1.894, 1.53158),
        (91.329, 2.676, None),
        (25.3288, 1.135, 1.90525),  # 5
        (13.0526, 5.997, None),
        (22.376, 0.86, 1.90366),
        (11.6282, 7.421, None),
        (-34.9625, 3.421, 1.80518),
        (-28.4069, 0.42, None),  # 10
        (-25.2063, 2.023, 1.744),
        (22.6892, d12, None),
        (71.915, 7.496, 1.6727),
        (-32.8022, d14, None),
        (44.3215, 8.508, 1.717),  # 15
        (-44.4384, d16, None),
        (99.3058, 6.813, 1.62041),
        (-16.1952, 1.319, 1.80518),
        (22.3046, 5.782, 1.497),
        (-25.6427, 1.361, None),  # 20
        (56.296, 4.307, 1.7432),
        (-94.1581, 42.92, None),
        (44.1395, 6.725, 1.57099),
        (-83.2513, 48.181, None),
        (230.6899, 6.812, 1.51633),  # 25
        (-19.6511, 1.701, 1.72047),
        (-36.3846, 33.985, None),
        (-48.8829, 4.182, 1.85026),
        (39.2875, 4.675, 1.497),
        (-42.3326, 0.114, None),  # 30
        (48.6703, 7.657, 1.497),
        (-62.5296, 4.534, None),
        (58.843, 2.444, 1.89286),
        (1429.2149, 13.342, None),
        (0.0, 49.915, 1.51633),  # 35
        (0.0, 0.0, None),  # 36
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
# The patent leaves out the minus sign.
out["f_2"] = abs(focal_length(lens))
print(json.dumps(out))
