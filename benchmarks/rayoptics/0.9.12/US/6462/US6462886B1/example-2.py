"""Zoom lens, 16 elements, 7.9 to 75.7 mm, f/2.26 to 3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.4  # no value depends on it

POSITIONS = {  # d5, d14, d25, d31, d33
    1: (1.0, 32.006, 2.745, 1.0, 2.020363),
    2: (37.008, 4.04, 8.245, 9.073, 2.050743),
    3: (59.871, 1.719, 16.745, 3.05, 2.026814),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0, 1.0106e-05, -1.3816e-09, -9.3101e-11),
    24: (0.0, -0.00072755, 4.2154e-06, -2.7226e-07),
    25: (0.0, -0.0001744, 1.0051e-05, -1.8599e-07),
    31: (0.0, -7.7314e-06, -1.9224e-07, 2.314e-09),
}  # fmt: skip


def rows(d5, d14, d25, d31, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, index."""
    return [
        (121.227, 1.0, 1.834),  # 1
        (59.336, 6.09, 1.4931),
        (-832.771, 0.1, None),
        (58.402, 5.2, 1.4931),
        (1279.099, d5, None),  # 5
        (26.964, 0.8, 1.7545),
        (10.468, 7.529, None),
        (-20.877, 2.023, 1.80741),
        (-18.539, 0.8, 1.6228),
        (27.615, 0.386, None),  # 10
        (23.782, 4.399, 1.84666),
        (-29.259, 0.549, None),
        (-21.92, 0.8, 1.7985),
        (-218.797, d14, None),
        (0.0, 0.8, None),  # 15
        (9.384, 4.302, 1.4931),
        (130.301, 1.487, None),
        (9.294, 2.785, 1.4931),
        (-168.781, 0.332, None),
        (-34.617, 0.8, 1.70055),  # 20
        (10.967, 0.27, None),
        (9.767, 1.344, 1.7985),
        (14.3, 0.616, None),
        (48.723, 0.8, 1.744),
        (16.655, d25, None),  # 25
        (19.722, 1.874, 1.7545),
        (6421.37, 0.911, None),
        (-20.672, 1.61, 1.7545),
        (-11.86, 0.108, None),
        (-11.726, 5.888, 1.75),  # 30
        (-22.987, d31, None),
        (0.0, 3.0, 1.5168),
        (0.0, d33, None),  # 33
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
