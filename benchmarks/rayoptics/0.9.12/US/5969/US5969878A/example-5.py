"""Zoom lens, 9 elements, 5.3 to 15.6 mm, f/2.8 to 4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.27  # no value depends on it

POSITIONS = {  # d6, d17, d19, d22
    1: (16.29, 1.15, 1.0, 5.10122),
    2: (7.13, 5.3, 1.61, 5.096468),
    3: (1.6, 15.64, 1.23, 5.106043),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.90292, 0.000129148, -3.20515e-06, 2.417e-07, -5.44885e-09),
    8: (-0.60047, 9.4783e-06, -3.25212e-05, 3.91974e-06, -1.67937e-07),
}  # fmt: skip


def rows(d6, d17, d19, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (16.752, 0.8, 1.6968),  # 1
        (6.487, 2.37, None),
        (-247.64, 0.8, 1.6968),
        (9.847, 1.43, None),
        (14.212, 1.3, 1.82027),  # 5
        (119.878, d6, None),
        (0.0, 0.5, None),
        (10.15, 1.48, 1.58313),
        (0.0, 0.1, None),
        (5.705, 1.09, 1.6935),  # 10
        (6.867, 1.77, None),
        (14.552, 0.8, 1.84666),
        (5.423, 1.2, None),
        (19.326, 1.4, 1.48749),
        (-13.107, 0.1, None),  # 15
        (6.626, 1.13, 1.48749),
        (8.101, d17, None),
        (21.274, 1.18, 1.48749),
        (-52.058, d19, None),
        (0.0, 2.0, 1.5168),  # 20
        (0.0, 1.1, 1.54072),
        (0.0, d22, None),  # 22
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
