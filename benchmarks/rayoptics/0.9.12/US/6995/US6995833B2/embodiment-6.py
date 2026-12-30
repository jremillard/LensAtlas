"""Catadioptric lithography lens 1:4 NA 1.2, water immersion, 193 nm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 193.0  # nm
STOP = 54
EPD = 1.0  # no value depends on it
DISTANCE = 64.34385  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    4: (1.401232, 1.49147e-08, 2.579155e-13, 3.658922e-18, 1.035637e-22, -1.45156e-26, 9.06477e-31, -2.572115e-35),
    19: (0.5274387, -1.257756e-08, -2.155703e-13, -3.96595e-18, -5.06193e-23, -4.372997e-27, 1.311557e-31, -5.268035e-36),
    23: (-0.1364948, 1.70104e-08, 1.028792e-12, 4.633252e-17, 1.448171e-21, 1.178716e-25, -4.598562e-30, 4.060472e-34),
    27: (-0.1364948, 1.70104e-08, 1.028792e-12, 4.633252e-17, 1.448171e-21, 1.178716e-25, -4.598562e-30, 4.060472e-34),
    43: (0.09591215, 1.241258e-10, -5.097072e-14, 8.978586e-19, 6.64364e-23, 1.503646e-27, -1.697847e-31, -5.610523e-36),
    48: (-1.006751, 6.714909e-09, 6.101093e-14, 1.03824e-18, 5.999548e-23, 1.557171e-28, -9.523159e-33, 7.662435e-37),
    52: (-0.4188964, 2.347743e-08, -8.697596e-14, 1.622228e-18, -2.628677e-22, 8.092818e-27, -1.071834e-31, 5.817902e-37),
    57: (-0.1722694, 1.154097e-08, -6.055947e-14, -1.460241e-19, 4.475631e-22, 1.797305e-26, -1.010578e-30, 1.323077e-35),
    60: (1.334718, -4.883784e-08, -4.3103e-12, 6.151464e-16, -6.867197e-20, 1.145948e-23, -7.68895e-28, 2.337414e-32),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-149.75183, 26.09099, 1.5609),  # 1
    (-218.44939, 1.0, None),
    (2396.67702, 28.97069, 1.5609),
    (-396.73989, 1.0, None),
    (516.09139, 35.82029, 1.5609),  # 5
    (-430.33907, 10.84902, None),
    (223.12587, 48.98928, 1.5609),
    (1383.40789, 1.0, None),
    (134.00369, 35.81423, 1.5609),
    (366.50519, 63.92927, None),  # 10
    (-1122.06589, 54.62215, 1.5609),
    (-19313.59036, 71.93406, None),
    (-113.02146, 55.79289, 1.5609),
    (-120.15251, 23.90335, None),
    (-374.64398, 41.20793, 1.5609),  # 15
    (-201.97208, 1.0, None),
    (-1488.50492, 43.3695, 1.5609),
    (-266.74881, 1.0, None),
    (232.61873, 46.79106, 1.5609),
    (-15265.01733, 423.31789, None),  # 20
    (-165.60762, 18.0, 1.5609),
    (2610.25929, 43.0, None),
    (-141.52101, 18.44904, 1.5609),
    (-384.71896, 39.37247, None),
    (-193.24884, -39.37247, "mirror"),  # 25
    (-384.71896, -18.44904, 1.5609),
    (-141.52101, -43.0, None),
    (2610.25929, -18.0, 1.5609),
    (-165.60762, -306.43207, None),
    (0.0, 247.45784, "mirror"),  # 30
    (-735.0, 23.74583, 1.5609),
    (-380.56645, 1.0, None),
    (-7249.2027, 26.11788, 1.5609),
    (-644.9778, 1.0, None),
    (640.81989, 32.87887, 1.5609),  # 35
    (-3860.84472, 291.02056, None),
    (0.0, -153.0, "mirror"),
    (-220.86072, -49.01253, 1.5609),
    (-690.1677, -72.88062, None),
    (-3677.9673, -18.0, 1.5609),  # 40
    (-151.94597, -71.35735, None),
    (577.21695, -18.0, 1.5609),
    (-610.59831, -15.33267, None),
    (-252.17496, -15.89391, 1.5609),
    (-300.5106, -38.31824, None),  # 45
    (-292.80069, -35.43518, 1.5609),
    (-950.77179, -1.0, None),
    (-245.97037, -53.99831, 1.5609),
    (2057.28159, -38.92896, None),
    (283.55268, -25.0, 1.5609),  # 50
    (-355227.48486, -1.0, None),
    (-328.66462, -37.86513, 1.5609),
    (2983.9632, -1.02024, None),
    (0.0, -10.11169, None),
    (-390.72131, -47.6515, 1.5609),  # 55
    (1425.98062, -9.92855, None),
    (-193.76429, -62.50116, 1.5609),
    (1899.01565, -3.72073, None),
    (-98.0575, -49.82863, 1.5609),
    (-185.70257, -1.0, None),  # 60
    (-104.55853, -55.79289, 1.5609),
    (0.0, -2.49568, 1.437),  # 62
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
out["magnification"] = magnification(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
