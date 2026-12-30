"""Zoom lens, 6 elements, 7.71 to 22.2 mm, f/2.84 to 5.27. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.39  # no value depends on it

POSITIONS = {  # d4, d10, d12, d14
    1: (14.62, 6.2, 4.44, 0.937364),
    2: (5.5, 14.44, 2.63, 0.92734),
    3: (1.09, 21.49, 2.0, 0.934598),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (140.8612, -3.26e-05, 2.7e-06, -4.97e-08, 3.22e-10),
    2: (-1.0, 0.000145, 4.9e-06, -3.68e-08, -1.46e-10),
    6: (-1.0, -0.000512, -8.53e-06, -3.48e-07, 0.0),
    12: (-8.4861, -5.41e-07, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d10, d12, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (147.423, 1.0, 1.8047),  # 1
        (6.739, 1.85, None),
        (10.59, 1.98, 1.84666),
        (28.703, d4, None),
        (0.0, 0.34, None),  # 5
        (8.098, 2.23, 1.58332),
        (-20.059, 0.63, None),
        (13.715, 1.83, 1.883),
        (-5.961, 0.45, 1.68893),
        (4.556, d10, None),  # 10
        (30.569, 1.78, 1.694),
        (-31.572, d12, None),
        (0.0, 0.8, 1.5168),
        (0.0, d14, None),  # 14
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
