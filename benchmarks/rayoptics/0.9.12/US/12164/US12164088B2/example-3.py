"""Projection lens with an image inside, 23 elements, 4.63 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 35
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    3: (0.0, 0.002730941, -0.000475975059, 2.81661393e-05, 3.25427295e-06, -4.96719965e-07, 1.4855809e-08, 1.34106298e-09, -1.26380763e-10, 1.66762058e-12, 2.93920926e-13, -1.45815817e-14, -1.88387252e-16, 2.86889896e-17, -2.67383556e-19, -2.48016874e-20, 4.68100944e-22, 8.19324225e-24, -1.99048598e-25),
    4: (-1.343417732, 0.00317823471, -0.000616806895, 4.40221698e-05, 1.75772294e-06, -2.23465322e-07, -6.07012591e-09, 9.71509954e-10, -1.06669048e-11, -1.90180482e-12, 6.79984851e-14, 1.94513933e-15, -1.23499827e-16, -9.77315587e-19, 1.10857684e-19, 1.20088014e-22, -4.88768786e-23, 4.32717514e-26, 8.34624807e-27),
    23: (-1.056307256, 0.0, 0.000124330043, -2.1044282e-05, 2.37813997e-06, 1.34616481e-08, -2.13485866e-08, 6.6222884e-10, 7.52235606e-11, -4.06672276e-12, -6.27801166e-14, 6.6472257e-15, -1.52145565e-16, 6.31455501e-18, 1.70725501e-19, -2.6592152e-20, 2.94005076e-22, 1.90185395e-23, -3.65849713e-25),
    24: (-2.09389829, 0.0, 0.000125368921, -1.45906588e-05, 7.41898309e-07, 1.87043697e-07, -1.80709804e-08, -1.04828992e-09, 1.34720385e-10, 2.10073064e-12, -4.91971866e-13, 6.32881199e-16, 1.0070829e-15, -8.81384616e-18, -1.18833235e-18, 1.28948504e-20, 7.58032945e-22, -6.2969007e-24, -2.01868555e-25),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (38.9825, 2.0009, 1.804),  # 1
    (25.3271, 3.3407, None),
    (0.0, 2.0006, 1.58313),
    (25.0, 7.6119, None),
    (75.1586, 1.2, 1.84666),  # 5
    (26.9129, 0.2213, None),
    (27.2973, 1.1, 1.7725),
    (11.5746, 13.345, None),
    (-15.7967, 1.8, 1.48749),
    (-44.0599, 1.7929, None),  # 10
    (-16.5497, 5.5231, 1.51742),
    (-20.1064, 2.2618, None),
    (177.4785, 8.5997, 1.8061),
    (-57.1584, 2.3453, None),
    (95.4359, 3.3138, 1.744),  # 15
    (-91.91, 36.6303, None),
    (36.2811, 13.4099, 1.497),
    (-25.658, 1.3015, 1.84666),
    (75.904, 0.1008, None),
    (39.7176, 1.2923, 1.84666),  # 20
    (30.1575, 17.0096, 1.497),
    (-34.9515, 10.9385, None),
    (-38.1062, 3.1385, 1.58313),
    (-30.3405, 9.9877, None),
    (70.3481, 9.0774, 1.80518),  # 25
    (-162.2828, 97.7884, None),
    (48.794, 1.5, 1.84666),
    (26.904, 7.5438, 1.801),
    (-818.5433, 20.212, None),
    (117.9005, 0.9231, 1.84666),  # 30
    (21.8785, 7.2051, 1.5168),
    (-171.1285, 3.5742, None),
    (61.9459, 2.4947, 1.80518),
    (-388.0297, 0.0007, None),
    (0.0, 12.271, None),  # 35
    (-25.7001, 0.9231, 1.7725),
    (28.8838, 5.5253, 1.497),
    (-31.2485, 8.4526, None),
    (160.1808, 7.0374, 1.497),
    (-28.1027, 2.0, None),  # 40
    (99.1904, 3.3267, 1.84666),
    (-273.4027, 12.7117, None),
    (0.0, 26.05, 1.51633),
    (0.0, 0.0, None),  # 44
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
lens = build(ROWS)
out["f"] = abs(focal_length(lens))
print(json.dumps(out))
