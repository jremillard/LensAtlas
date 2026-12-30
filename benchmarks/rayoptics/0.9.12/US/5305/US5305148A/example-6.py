"""Zoom lens, 3 elements, 36.19 to 67.7 mm, f/5.8 to 9.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d5, d7
    1: (10.97, 24.3, 5.59637),
    2: (11.63, 17.33, 19.99692),
    3: (11.55, 12.64, 38.48148),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -5.63e-05, -4.46e-07, -8.74e-10, -1.77e-11),
}  # fmt: skip


def rows(d2, d5, d7):
    """Surfaces 1 to 7: radius (0 is flat), thickness, index."""
    return [
        (17.94, 1.5, 1.58306),  # 1
        (12.95, d2, None),
        (69.27, 3.0, 1.497),
        (-14.66, 2.74, None),
        (0.0, d5, None),  # 5
        (-16.93, 1.7, 1.71299),
        (-81.53, d7, None),  # 7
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
