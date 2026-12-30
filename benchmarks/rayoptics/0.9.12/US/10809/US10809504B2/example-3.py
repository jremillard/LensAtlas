"""Zoom lens, 22 elements, 7.708 to 343.763 mm, f/1.85 to 5.59. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 21
EPD = 0.39  # no value depends on it

POSITIONS = {  # d10, d20, d24, d30, d36, d41
    1: (0.5, 52.478, 16.556, 12.186, 0.501, 4.551668),
    2: (33.884, 3.666, 22.9, 17.874, 3.897, 4.552099),
    3: (55.611, 0.323, 0.5, 1.012, 24.775, 4.562433),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (0.0, 0.0, 3.7058698e-07, -1.8884281e-08, -4.8230436e-10, 1.0334788e-10, -1.9670041e-12, -1.7111326e-13, 5.0067901e-15, 1.3034037e-16, -4.5372292e-18, -4.6645387e-20, 1.8403038e-21, 6.3445883e-24, -2.8180379e-25),
    3: (0.0, 2.5827682e-20, -6.9860208e-07, 3.7961507e-08, 1.2154664e-09, -3.0106945e-10, 1.262699e-11, 9.131833e-14, -1.6111513e-14, 1.8644962e-16, 6.6378479e-18, -1.4213404e-19, -4.6887665e-22, 2.7172422e-23, -1.5065309e-25),
    11: (0.0, 2.3758859e-20, -3.3336819e-06, 1.4126902e-06, -2.6714457e-07, 1.5171453e-08, 9.9837757e-10, -9.6261155e-11, -3.7804894e-12, 2.331288e-13, 1.5616713e-14, -2.2938266e-16, -3.2095688e-17, 4.2792985e-20, 2.2165404e-20),
    25: (0.0, 0.0, -7.0092154e-07, 0.0, 1.5200564e-10, 0.0, 1.9333653e-12, 0.0, 5.1218957e-15, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    26: (0.0, 0.0, 2.908177e-06, 0.0, 5.9802474e-10, 0.0, -4.3096701e-13, 0.0, 9.2694517e-15, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d10, d20, d24, d30, d36, d41):
    """Surfaces 1 to 41: radius (0 is flat), thickness, index."""
    return [
        (-147.7802, 0.999, 1.720467),  # 1
        (142.6801, 0.541, None),
        (146.12213, 12.498, 1.433871),
        (-114.81355, 7.844, None),
        (151.78338, 7.801, 1.433871),  # 5
        (-229.50945, 0.1, None),
        (96.10461, 7.545, 1.433871),
        (-994.43644, 0.201, None),
        (61.7187, 4.506, 1.719995),
        (121.37553, d10, None),  # 10
        (82.31234, 0.7, 2.001003),
        (15.32362, 4.521, None),
        (-122.65155, 0.699, 1.910823),
        (50.22885, 0.907, None),
        (165.45916, 5.852, 1.89286),  # 15
        (-13.10393, 0.711, 1.882997),
        (117.83046, 1.237, None),
        (28.17743, 3.261, 1.56384),
        (-75.2298, 0.701, 1.8919),
        (174.26193, d20, None),  # 20
        (0.0, 2.499, None),
        (-31.45084, 0.709, 1.8919),
        (43.35043, 2.158, 1.92286),
        (-229.65218, d24, None),
        (55.54359, 6.373, 1.699998),  # 25
        (-67.16304, 0.101, None),
        (38.98461, 8.185, 1.53775),
        (-83.52611, 0.701, 1.882997),
        (32.886, 5.552, 1.516798),
        (508.69518, d30, None),  # 30
        (38.86747, 7.655, 1.516798),
        (-61.04966, 1.69, None),
        (67.77318, 0.698, 1.882997),
        (19.08777, 10.52, 1.572501),
        (-20.84935, 0.699, 1.8515),  # 35
        (-133.0275, d36, None),
        (102.92716, 1.771, 1.437001),
        (-348.07297, 5.8, None),
        (0.0, 33.0, 1.608589),
        (0.0, 13.2, 1.516329),  # 40
        (0.0, d41, None),  # 41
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
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
