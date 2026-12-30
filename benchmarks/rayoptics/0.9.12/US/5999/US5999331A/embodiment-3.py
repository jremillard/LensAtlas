"""Zoom lens, 5 elements, 20.6 to 39 mm, f/5.64 to 7.09. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d11
    1: (6.272, 5.499964),
    2: (3.343, 13.245578),
    3: (1.193, 24.008846),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 0.00043712, 6.2339e-05, -8.3672e-06, 7.6826e-07, -2.7472e-08, 0.0),
    2: (0.0, 0.00093935, 1.5469e-05, 8.8057e-07, 1.2334e-07, -9.9052e-09, 0.0),
    8: (0.0, 0.00024954, -1.561e-05, 1.2143e-06, -4.5018e-08, 7.7937e-10, -4.5239e-12),
    9: (0.0, 6.553e-05, -5.802e-06, 2.7587e-07, -6.3112e-09, -4.8824e-12, 1.0643e-12),
}  # fmt: skip


def rows(d7, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (-15.057, 1.4, 1.84506),  # 1
        (-18.598, 1.6, None),
        (0.0, 1.5, None),
        (-16.29, 1.0, 1.80518),
        (-19.967, 0.1, None),  # 5
        (53.611, 2.6, 1.48749),
        (-7.324, d7, None),
        (-79.385, 2.5, 1.5251),
        (-35.666, 4.296, None),
        (-7.05, 0.8, 1.757),  # 10
        (-26.144, d11, None),  # 11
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
