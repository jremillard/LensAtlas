"""Wide projection lens with intermediate picture. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 33  # not given in the patent
EPD = 0.25  # no value depends on it

POSITIONS = {  # d26, d29, d45, d52
    1: (97.5, 6.78, 2.0, 0.0264),
    2: (91.6, 8.67, 6.02, 0.0264),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20, A21
    1: (-1.76148269, -8.0288792e-16, 0.0010774083, -0.00033224758, 5.1508443e-05, -4.5903267e-06, 2.264473e-07, -3.6422752e-09, -2.3579547e-10, 1.5049966e-11, -2.2829856e-13, -8.1718235e-15, 3.8691327e-16, -3.240023e-18, -1.3384878e-19, 3.5384486e-21, -1.2528064e-23, -6.1779429e-25, 9.3011614e-27, -4.1728265e-29),
    2: (-1.034882007, -3.1633119e-16, 0.0014061097, -0.00051425735, 9.1283428e-05, -8.9522989e-06, 4.4015481e-07, -1.0554682e-09, -1.1001913e-09, 5.1105509e-11, -1.4264738e-14, -6.9531032e-14, 1.8799388e-15, 1.6772189e-17, -1.6227326e-18, 2.0453846e-20, 2.9929765e-22, -9.8161254e-24, 7.6279426e-26, -8.0117377e-29),
    23: (0.0, 3.4597817e-20, 8.0094429e-05, -3.2886283e-06, -1.1068367e-07, -6.1226036e-09, 1.790834e-09, 1.9968105e-10, -3.5592894e-11, -1.5574703e-13, 2.1454634e-13, -5.7342871e-15, -5.4630591e-16, 2.6263862e-17, 4.954651e-19, -4.4995797e-20, 2.1459976e-22, 2.7668331e-23, -4.4919234e-25, 0.0),
    24: (0.0, -3.2877609e-20, 7.8043502e-05, 6.5321698e-07, -6.9688699e-07, 2.5466238e-08, 5.9571614e-09, -5.6194926e-10, -1.210464e-11, 3.3810511e-12, -8.3593219e-14, -7.4993385e-15, 4.5359285e-16, 8.8073304e-19, -7.4216721e-19, 1.8407124e-20, 2.6644388e-22, -1.8200182e-23, 2.2669167e-25, 0.0),
}  # fmt: skip


def rows(d26, d29, d45, d52):
    """Surfaces 1 to 52: radius (0 is flat), thickness, index."""
    return [
        (-32.5278, 5.6, 1.53158),  # 1
        (-403.8257, 3.5954, None),
        (48.4465, 1.8, 1.7725),
        (23.3214, 5.1653, None),
        (35.1492, 1.25, 1.84666),  # 5
        (18.1194, 4.6972, None),
        (31.109, 1.1, 1.7725),
        (14.1635, 16.7517, None),
        (-19.918, 6.8585, 1.48749),
        (-72.3758, 0.4322, None),  # 10
        (-48.424, 7.5285, 1.51742),
        (-31.0219, 2.4325, None),
        (85.3382, 2.2644, 1.80518),
        (-385.6206, 1.7376, None),
        (0.0, 11.4429, 1.77249),  # 15
        (-57.8548, 42.5973, None),
        (56.5788, 10.2174, 1.497),
        (-29.6689, 1.3, 1.84666),
        (-104.1687, 3.6008, None),
        (0.0, 1.25, 1.84666),  # 20
        (28.8421, 15.4487, 1.59282),
        (-40.8593, 1.8707, None),
        (-56.423, 4.0, 1.51633),
        (-41.2883, 30.3603, None),
        (76.2537, 7.3601, 1.92286),  # 25
        (-1280.4171, d26, None),
        (65.5218, 1.01, 1.89286),
        (21.8197, 7.9926, 1.9011),
        (-200.7593, d29, None),
        (45.117, 0.9, 1.91082),  # 30
        (15.9056, 0.2474, None),
        (16.4278, 5.4679, 1.51742),
        (-530.3696, 14.4313, None),
        (71.1731, 3.8, 1.497),
        (-24.6532, 5.4865, None),  # 35
        (-33.1029, 1.0003, 1.80518),
        (-152.9867, 1.2245, None),
        (-52.6112, 5.005, 1.90043),
        (-84.2651, 3.6833, None),
        (-22.7072, 1.0, 1.90366),  # 40
        (98.1341, 0.9799, None),
        (530.7392, 4.6533, 1.89286),
        (-33.0861, 0.4962, None),
        (88.7633, 6.2991, 1.497),
        (-32.4165, d45, None),  # 45
        (277.7775, 2.0046, 1.48749),
        (134.6603, 0.4004, None),
        (162.3311, 3.973, 1.744),
        (-77.8311, 12.72, None),
        (0.0, 23.0, 1.51633),  # 50
        (0.0, 3.0, 1.48749),
        (0.0, d52, None),  # 52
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["image_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["image_2"] = focus(lens)
print(json.dumps(out))
