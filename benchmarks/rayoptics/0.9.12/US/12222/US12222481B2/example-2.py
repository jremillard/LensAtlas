"""Projection zoom lens with an image inside, 26 elements, 1 to 2 mm, f/2.41. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 35
EPD = 0.05  # no value depends on it

POSITIONS = {  # d24, d32, d34, d43, d49
    1: (3.97, 11.62, 0.1, 0.93, 0.2),
    2: (3.37, 5.54, 3.37, 1.19, 3.36),
    3: (4.05, 1.7, 3.86, 0.1, 7.11),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    1: (-1.712525059, -0.02657126629107, 0.02356606744837, -0.004245786345567, -0.0005162727724147, 0.0002752325033301, -1.627533562437e-05, -6.674186860013e-06, 1.044996133028e-06, 5.072944254625e-08, -2.09080382229e-08, 5.92075322663e-10, 1.938450386881e-10, -1.396230021405e-11, -7.281086785739e-13, 9.641868103882e-14, -3.591446974526e-16, -2.335100345004e-16, 6.651692452794e-18),
    2: (-218.329596581, -0.02418919615761, 0.01349906820549, 0.001362228474816, -0.001767331906448, 0.0001898029436868, 7.076993010844e-05, -1.450082941842e-05, -1.310692750019e-06, 4.836599399743e-07, 2.536591745737e-09, -8.687859824519e-09, 3.021568264466e-10, 8.765369074892e-11, -5.098366689812e-12, -4.687961676866e-13, 3.464000300969e-14, 1.035201480596e-15, -8.86868721594e-17),
    21: (0.0, -0.001189160703338, 0.003784162623285, -0.003136536619849, 0.000808376007983, 0.0005594606187786, -0.0004097788541675, 2.078851519349e-05, 4.641278203757e-05, -9.301616560602e-06, -2.301321238618e-06, 7.782930262603e-07, 4.024042409897e-08, -3.036398806511e-08, 6.773987056164e-10, 5.830632731873e-10, -3.516127760951e-11, -4.456246692072e-12, 3.676228474631e-13),
    22: (0.0, -1.628371982061e-05, 0.002309512669279, 0.0003694382302366, -0.001187935194638, 0.0007151358269646, -4.834447517677e-05, -0.0001162013917055, 3.449328475274e-05, 5.99871250076e-06, -3.784975255597e-06, 9.764923152176e-08, 1.775748966613e-07, -2.009278273694e-08, -3.516265516632e-09, 6.742979303452e-10, 1.072830403458e-11, -7.312585479508e-12, 3.292049531661e-13),
}  # fmt: skip


def rows(d24, d32, d34, d43, d49):
    """Surfaces 1 to 54: radius (0 is flat), thickness, index."""
    return [
        (-7.9076, 1.3546, 1.53158),  # 1
        (-19.9175, 0.2181, None),
        (17.2973, 0.4184, 1.6516),
        (4.8848, 1.6665, None),
        (11.6684, 0.2987, 1.72916),  # 5
        (4.44, 1.4227, None),
        (88.9615, 0.2629, 1.62041),
        (5.4548, 1.4208, None),
        (-7.1277, 2.1911, 1.804),
        (-9.9889, 0.04, None),  # 10
        (23.6527, 1.9992, 1.804),
        (-15.0803, 8.0439, None),
        (-28.9479, 0.736, 1.80809),
        (-10.2122, 2.3604, None),
        (16.3823, 2.577, 1.43875),  # 15
        (-6.4053, 0.2389, 1.80518),
        (-9.831, 0.6302, None),
        (70.7006, 0.239, 1.84666),
        (6.137, 3.0894, 1.497),
        (-10.216, 0.3633, None),  # 20
        (-14.7847, 1.2947, 1.51633),
        (-7.9671, 12.9465, None),
        (12.2561, 2.9461, 1.804),
        (-77.239, d24, None),
        (-13.1151, 0.7966, 1.76182),  # 25
        (17.9625, 1.5051, None),
        (-26.2823, 2.9875, 1.80518),
        (-10.1815, 0.0398, None),
        (8.7624, 2.9875, 1.804),
        (66.9962, 0.6301, None),  # 30
        (-47.8103, 0.5977, 1.58913),
        (7.6424, d32, None),
        (57.3316, 0.6138, 1.7495),
        (-18.0316, d34, None),
        (0.0, 0.0399, None),  # 35
        (6.3073, 1.2424, 1.6968),
        (-8.7478, 0.0325, None),
        (-8.3849, 0.1994, 1.72825),
        (5.3492, 1.3257, None),
        (-4.8791, 0.2289, 1.59551),  # 40
        (-99.1629, 0.0398, None),
        (21.6115, 1.1998, 1.4565),
        (-6.1365, d43, None),
        (8.7291, 1.6773, 1.43875),
        (-9.1683, 2.0061, None),  # 45
        (-6.3378, 0.259, 1.8061),
        (-62.3793, 0.0397, None),
        (78.8909, 0.8488, 1.80809),
        (-12.939, d49, None),
        (17.5899, 1.7795, 1.89286),  # 50
        (-39.8773, 2.5295, None),
        (0.0, 4.9794, 1.51633),
        (0.0, 0.2091, 1.51633),
        (0.0, 0.0256, None),  # 54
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
