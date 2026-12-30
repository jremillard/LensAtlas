"""Zoom lens, 8 elements, 6.008 to 17.998 mm, f/2.77 to 4.04. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.3  # no value depends on it

POSITIONS = {  # d6, d10, d11, d16, d18
    1: (0.80018, 12.67757, 6.26991, 1.70036, 4.14771),
    2: (8.47206, 5.00686, 5.19965, 2.60388, 4.30945),
    3: (12.0793, 1.39837, 1.19782, 9.42234, 1.49796),
}

ASPHERES = {  # surface: K, A4, A6, A8
    7: (0.0, 0.00020496, -3.4919e-06, 7.4208e-09),
    8: (0.0, -0.00036883, 3.4613e-06, -9.0209e-07),
    12: (0.0, 0.00054882, -1.8282e-05, 1.6707e-06),
    15: (0.0, -0.0081049, -0.00043019, -3.1973e-05),
    16: (0.0, -0.0064092, -0.00073362, 2.9898e-05),
}  # fmt: skip


def rows(d6, d10, d11, d16, d18):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (32.0016, 1.0, 1.7552),  # 1
        (10.0102, 2.8, None),
        (0.0, 12.0, 1.8061),
        (0.0, 0.3, None),
        (23.5519, 3.1, 1.72916),  # 5
        (-24.7555, d6, None),
        (-21.9861, 0.9, 1.8061),
        (5.7215, 0.6, None),
        (7.9386, 2.5, 1.7847),
        (-388.5176, d10, None),  # 10
        (0.0, d11, None),
        (5.6674, 4.0, 1.7432),
        (-19.0, 0.7, 1.84666),
        (7.7986, 0.3, None),
        (3.8662, 1.0, 1.6935),  # 15
        (3.6817, d16, None),
        (13.0325, 2.0, 1.48749),
        (201.0398, d18, None),
        (0.0, 1.5, 1.54771),
        (0.0, 0.8, None),  # 20
        (0.0, 0.75, 1.51633),
        (0.0, 1.3599, None),  # 22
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
