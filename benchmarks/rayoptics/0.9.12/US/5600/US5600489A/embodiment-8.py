"""Zoom lens for a copying machine, 5 elements, 209.7 to 185.5 mm, f/7 to 6.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d9, d11
    1: (1.916, 4.058, 393.7182),
    2: (15.244, 17.917, 241.8334),
    3: (14.998, 18.187, 519.3996),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -2.161e-07, 1.153e-12, -3.057e-13, -2.886e-18),
}  # fmt: skip


def rows(d2, d9, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (-129.82, 3.8, 1.5407),  # 1
        (-468.78, d2, None),
        (45.94, 8.3, 1.713),
        (96.84, 6.3, None),
        (-2124.5, 3.1, 1.5927),  # 5
        (42.19, 4.7, None),
        (0.0, 0.9, None),
        (74.66, 4.3, 1.7725),
        (-152.41, d9, None),
        (183.22, 5.0, 1.5168),  # 10
        (88.72, d11, None),  # 11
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
