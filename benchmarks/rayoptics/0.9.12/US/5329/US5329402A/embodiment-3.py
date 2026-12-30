"""Zoom lens, 8 elements, 24.7 to 48.5 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d15, d16
    1: (18.3776, 0.318, 39.245),
    2: (7.6546, 4.418, 45.4448),
    3: (0.497, 8.418, 54.9444),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.245, 4.71396e-07, -7.8795e-08, 6.36924e-10, -3.04615e-12),
}  # fmt: skip


def rows(d6, d15, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (44.902, 1.7, 1.64),  # 1
        (13.353, 7.0, None),
        (86.696, 1.6, 1.713),
        (28.24, 4.38, None),
        (24.798, 2.7, 1.80458),  # 5
        (44.272, d6, None),
        (42.509, 3.5, 1.66755),
        (-105.336, 2.8, None),
        (22.287, 5.0, 1.6968),
        (-58.354, 0.4, None),  # 10
        (-38.206, 6.5, 1.86074),
        (21.49, 0.82, None),
        (60.807, 1.0, 1.84042),
        (16.783, 5.0, 1.59507),
        (-20.535, d15, None),  # 15
        (0.0, d16, None),  # 16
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
