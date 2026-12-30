"""Zoom lens, 5 elements, 36 to 68 mm, f/4.6 to 5.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9, d11
    1: (18.728, 8.55, 36.659323),
    2: (8.755, 18.118, 36.658219),
    3: (1.5, 31.263, 36.659163),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 3.3483e-05, -1.9746e-07, 1.9058e-09, -8.6483e-12, 2.3793e-14),
    3: (0.0, -9.4605e-05, 3.9144e-08, -3.4518e-09, -1.3838e-11, -6.7019e-15),
    4: (0.0, -8.2213e-05, 1.966e-07, -7.6263e-09, 5.7621e-11, -2.2104e-13),
    6: (0.0, -8.8609e-06, -5.825e-08, 6.2214e-10, -7.0746e-12, 4.2625e-14),
    8: (0.0, 7.0467e-05, 1.6893e-07, -6.1804e-09, 1.7539e-12, -7.6304e-14),
    9: (0.0, 0.00014195, 3.4389e-07, 2.1065e-09, -1.772e-11, -4.1558e-13),
}  # fmt: skip


def rows(d4, d9, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (-342.711, 1.515, 1.765),  # 1
        (19.145, 4.738, None),
        (42.2, 4.222, 1.7552),
        (199.223, d4, None),
        (0.0, 3.0, None),  # 5
        (14.487, 6.2, 1.5817),
        (-193.57, 4.464, None),
        (-59.348, 3.061, 1.84666),
        (733.536, d9, None),
        (40.277, 2.0, 1.7552),  # 10
        (33.55, d11, None),  # 11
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
