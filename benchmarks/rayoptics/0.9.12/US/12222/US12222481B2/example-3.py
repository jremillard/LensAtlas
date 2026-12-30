"""Projection zoom lens with an image inside, 26 elements, 1 to 2 mm, f/2.41. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 35
EPD = 0.05  # no value depends on it

POSITIONS = {  # d22, d32, d34, d43, d49
    1: (13.05, 10.77, 0.32, 0.1, 0.1),
    2: (13.58, 4.64, 1.93, 0.74, 3.45),
    3: (14.27, 1.12, 2.24, 0.1, 6.6),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    1: (-1.664450779, -0.026917922144, 0.02408475058936, -0.004337276061487, -0.0005397187080221, 0.0002843400241519, -1.640774845587e-05, -6.984518854812e-06, 1.079986170871e-06, 5.463037850055e-08, -2.185472715226e-08, 6.014346930959e-10, 2.045222440524e-10, -1.465158442295e-11, -7.742007962859e-13, 1.024742526925e-13, -3.952739375672e-16, -2.506764309537e-16, 7.234390247682e-18),
    2: (-173.621113856, -0.02353330321822, 0.01377690424065, 0.001379587272547, -0.001842175511015, 0.0002012261487425, 7.51120236823e-05, -1.559825231919e-05, -1.417994104354e-06, 5.297773088324e-07, 2.788990627693e-09, -9.693592978523e-09, 3.397266058514e-10, 9.96196707684e-11, -5.839076997376e-12, -5.426525257601e-13, 4.041220269823e-14, 1.220331971306e-15, -1.053877620354e-16),
    21: (0.0, -0.001461840245686, 0.003713068904568, -0.002795471687902, 0.0007766198648758, 0.0004572337710741, -0.0003756090850682, 2.933875527057e-05, 4.06484309339e-05, -9.200164135374e-06, -1.885780170356e-06, 7.232281596103e-07, 2.652896176383e-08, -2.712995802792e-08, 8.213281359321e-10, 5.042468966683e-10, -3.297326506632e-11, -3.740390117812e-12, 3.223379097188e-13),
    22: (0.0, 0.0002595833113763, 0.001774560048339, 0.0007981455290682, -0.001109207084608, 0.0005821819354564, -3.683337619356e-05, -9.846037864989e-05, 3.06988936228e-05, 4.807880062866e-06, -3.38662177622e-06, 1.301400446832e-07, 1.571777318993e-07, -1.977600926304e-08, -3.003811506462e-09, 6.39829606298e-10, 5.674705297861e-12, -6.819011287975e-12, 3.300939480085e-13),
}  # fmt: skip


def rows(d22, d32, d34, d43, d49):
    """Surfaces 1 to 54: radius (0 is flat), thickness, index."""
    return [
        (-7.7773, 1.3543, 1.53158),  # 1
        (-19.9137, 0.3001, None),
        (16.9882, 0.418, 1.6516),
        (4.9067, 1.6495, None),
        (11.4032, 0.3064, 1.744),  # 5
        (4.3865, 1.2669, None),
        (21.5939, 0.263, 1.62041),
        (4.9047, 1.6054, None),
        (-6.2095, 2.1717, 1.804),
        (-9.0057, 0.0398, None),  # 10
        (24.8432, 2.1905, 1.804),
        (-14.4209, 8.0472, None),
        (-29.5479, 0.9253, 1.80809),
        (-10.4383, 2.3949, None),
        (15.8711, 2.4848, 1.43875),  # 15
        (-6.4292, 0.2391, 1.84666),
        (-9.5453, 0.3836, None),
        (61.01, 0.5169, 1.84666),
        (6.1359, 3.0886, 1.497),
        (-10.2921, 0.6647, None),  # 20
        (-14.4261, 1.2942, 1.51633),
        (-7.9656, d22, None),
        (11.3838, 3.202, 1.8061),
        (-157.8296, 3.8103, None),
        (-13.4818, 0.6763, 1.80518),  # 25
        (18.1126, 1.3192, None),
        (-31.7601, 2.3193, 1.7888),
        (-9.6429, 0.0399, None),
        (8.5913, 2.987, 1.804),
        (61.4199, 0.4848, None),  # 30
        (-28.6898, 0.5974, 1.58313),
        (7.483, d32, None),
        (34.9149, 0.6666, 1.80518),
        (-15.9409, d34, None),
        (0.0, 0.2116, None),  # 35
        (6.4936, 1.2196, 1.6968),
        (-8.9573, 0.0562, None),
        (-8.1966, 0.1991, 1.8),
        (5.3859, 1.1389, None),
        (-5.2873, 0.7995, 1.7552),  # 40
        (-38.2306, 0.0399, None),
        (15.3762, 1.5747, 1.43875),
        (-6.0942, d43, None),
        (10.328, 1.6603, 1.4565),
        (-9.6949, 2.6221, None),  # 45
        (-6.0964, 0.2591, 1.7495),
        (-82.3001, 0.04, None),
        (65.8405, 0.8658, 1.80809),
        (-13.65, d49, None),
        (12.1608, 1.9089, 1.89286),  # 50
        (-467.0656, 2.5291, None),
        (0.0, 4.9785, 1.51633),
        (0.0, 0.2091, 1.51633),
        (0.0, 0.0268, None),  # 54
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
# The patent leaves out the minus sign.
out["f_1"] = abs(focal_length(lens))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = abs(focal_length(lens))
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = abs(focal_length(lens))
print(json.dumps(out))
