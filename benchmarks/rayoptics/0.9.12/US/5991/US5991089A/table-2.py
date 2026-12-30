"""Long projection lens for a large liquid crystal panel, 555-612 mm, F/4.5-4.7, table 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.1  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d4, d6, d11, d12
    1: (15244.0, 140.587, 55.451, -216.496, 504.021),
    2: (5997.26, 143.373, 55.451, -176.092, 503.946),
    3: (4345.28, 145.62, 55.451, -147.183, 504.023),
    4: (5966.4, 143.373, 40.929, -132.0, 503.993),
    5: (6017.35, 143.373, 70.036, -215.74, 504.019),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -7.2724e-09, 2.0437e-12, -4.3841e-16, 2.1119e-20, 2.7645e-24, 4.6551e-31),
    2: (0.0, 2.5764e-08, 4.6251e-12, -1.0544e-15, 1.3024e-19, -3.7725e-24, 3.5026e-29),
    10: (0.0, 1.0147e-07, -2.0828e-11, 8.703e-15, -3.5103e-18, 8.7106e-22, -8.5534e-26),
    11: (0.0, 6.4862e-08, -1.5431e-11, 1.0319e-15, 6.3748e-19, -1.9275e-22, 1.7923e-26),
}  # fmt: skip


def rows(d4, d6, d11, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (123.4725, 23.0, 1.49354),  # 1
        (268.9281, 6.37, None),
        (185.702, 11.0, 1.81263),
        (122.5292, d4, None),
        (999.8936, 15.0, 1.59142),  # 5
        (-280.9443, d6, None),
        (0.0, 15.0, None),
        (-465.4986, 13.0, 1.60548),
        (-215.122, 41.33, None),
        (-133.5451, 9.0, 1.49354),  # 10
        (1999.9999, d11, None),
        (0.0, d12, None),  # 12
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_1"] = magnification(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table)
out["f_4"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_4"] = magnification(lens)
distance, *spaces = POSITIONS[5]
table = rows(*spaces)
lens = build(table)
out["f_5"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_5"] = magnification(lens)
print(json.dumps(out))
