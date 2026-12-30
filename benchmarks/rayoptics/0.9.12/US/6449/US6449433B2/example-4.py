"""Zoom lens, 16 elements, 7.4 to 49.6 mm, f/2.88 to 3.63. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.37  # no value depends on it

POSITIONS = {  # d5, d14, d24, d28, d32
    1: (1.0, 22.063, 1.81, 1.0, 2.035429),
    2: (32.186, 1.444, 6.45, 5.337, 2.040433),
    3: (36.134, 1.3, 1.0, 17.559, 2.041405),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, 4.0063e-05, 3.9528e-07, -2.9922e-09),
    18: (0.0, -0.00011545, -9.6168e-07, 1.6989e-08),
}  # fmt: skip


def rows(d5, d14, d24, d28, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, index."""
    return [
        (60.59, 1.2, 1.84666),  # 1
        (47.616, 5.549, 1.4931),
        (603.843, 0.1, None),
        (39.319, 4.325, 1.4931),
        (105.185, d5, None),  # 5
        (50.395, 0.8, 1.85),
        (8.808, 5.35, None),
        (-22.935, 0.8, 1.85),
        (16.429, 5.107, 1.71736),
        (-17.5, 0.1, None),  # 10
        (54.395, 2.0, 1.84506),
        (1000.0, 1.278, None),
        (-19.69, 0.8, 1.7545),
        (-77.927, d14, None),
        (0.0, 0.8, None),  # 15
        (12.783, 2.898, 1.85),
        (105.738, 3.453, None),
        (37.506, 2.226, 1.84506),
        (9.939, 1.104, None),
        (12.962, 4.135, 1.6968),  # 20
        (-8.915, 0.8, 1.84666),
        (26007.802, 1.396, None),
        (186.617, 2.183, 1.8335),
        (-21.147, d24, None),
        (38.703, 0.8, 1.85),  # 25
        (13.436, 4.085, None),
        (14.114, 1.362, 1.8335),
        (18.526, d28, None),
        (16.513, 1.967, 1.48749),
        (44.597, 1.479, None),  # 30
        (0.0, 3.0, 1.5168),
        (0.0, d32, None),  # 32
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
