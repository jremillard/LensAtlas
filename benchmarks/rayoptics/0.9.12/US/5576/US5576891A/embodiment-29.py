"""Zoom lens, 7 elements, 39.125 to 101.72 mm, f/4.6 to 8.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d14
    1: (15.94, 6.985242),
    2: (7.64, 30.69822),
    3: (2.5, 68.87722),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-1.11658, -4.73081e-06, -1.08732e-07, 4.41677e-09, -4.33579e-11),
    10: (0.39514, -9.821e-06, -5.42638e-08, -9.14917e-10, 4.48008e-12),
}  # fmt: skip


def rows(d8, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (16.267, 2.16, 1.58144),  # 1
        (36.47, 1.78, None),
        (-17.389, 1.5, 1.883),
        (20.571, 4.48, 1.58913),
        (-20.112, 0.68, None),  # 5
        (57.801, 3.37, 1.58313),
        (-19.086, 0.5, None),
        (0.0, d8, None),
        (-92.285, 3.4, 1.70154),
        (-19.919, 2.35, None),  # 10
        (-14.06, 1.5, 1.7433),
        (-706.221, 3.14, None),
        (-19.981, 1.8, 1.5168),
        (-42.252, d14, None),  # 14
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
