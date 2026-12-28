"""US20170010441A1/example-1: camera lens, 9 elements, 35.328 mm, f/2.09. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 35.328 / 2.09

ASPHERES = {  # surface: conic constant, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    9: (-1.04748686, -1.2643757e-18, 0.00010564294, -8.4672574e-05, -4.0381816e-05, 5.4863043e-05, -1.8547523e-05, 7.190582e-07, 1.0273073e-06, -2.320972e-07, 2.3251601e-10, 6.8269048e-09, -9.6610366e-10, -1.0773615e-11, 1.8361819e-11, -1.874242e-12, -3.8276515e-14, 1.836762e-14, -9.0677432e-16),
    10: (-0.54007933, -1.6447749e-18, 0.00013648227, -1.8257331e-05, -0.0001475082, 0.00013195012, -4.3615873e-05, 2.5433238e-06, 1.9712984e-06, -3.9405286e-07, -2.7267968e-08, 1.3302317e-08, -2.2666307e-10, -2.2810661e-10, 1.2408051e-11, 2.0954425e-12, -1.6023253e-13, -8.2114964e-15, 7.4848161e-16),
    15: (-2.6703883, -1.9493628e-18, -0.00025784133, 0.00027063703, -0.00011145518, 1.3088266e-05, 2.9935319e-06, -8.865308e-07, 7.460233e-09, 1.880599e-08, -1.4435222e-09, -1.6166265e-10, 2.3633018e-11, 8.1185882e-14, -1.4708308e-13, 6.7434567e-15, 1.9896264e-16, -2.8464253e-17, 8.5380389e-19),
    16: (9.635854, -3.1677145e-18, -1.1573006e-05, 6.7399444e-05, -2.2887143e-05, 2.1959363e-08, 9.7674734e-07, -3.6780866e-08, -3.5471268e-08, 3.4858475e-09, 5.0526237e-10, -7.5632002e-11, -2.8646816e-12, 7.4736294e-13, -5.0468383e-16, -3.7482823e-15, 8.0823827e-17, 7.8330549e-18, -2.782782e-19),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (48.07692, 2.794, (1.883, 40.76)),  # 1
    (192.30769, 0.1, None),
    (26.31582, 4.01, (1.755, 52.32)),
    (0.0, 0.925, (1.89286, 20.36)),
    (82.50135, 3.214, None),  # 5
    (-249.99982, 0.85, (1.755, 52.32)),
    (19.88862, 7.498, None),
    (0.0, 3.994, None),  # 8: stop
    (62.31229, 3.125, (1.61881, 63.85)),
    (-21.92593, 0.225, None),  # 10
    (-20.27815, 4.385, (1.7725, 49.6)),
    (-10.33058, 0.86, (1.60342, 38.03)),
    (21.89752, 7.5, (1.7725, 49.6)),
    (-21.89752, 5.519, None),
    (-14.20456, 1.0, (1.51633, 64.06)),  # 15
    (-96.37645, 8.806, None),
    (0.0, 2.85, (1.5168, 64.2)),
    (0.0, 1.787, None),
]


def build():
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
            )
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


lens = build()
out = {"f": first_order(lens).efl}
out["bf"] = first_order(lens).bfl
print(json.dumps(out))
