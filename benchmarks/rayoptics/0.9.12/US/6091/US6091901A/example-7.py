"""Zoom lens, 8 elements, 30.49 to 143.56 mm, f/4.6 to 13.15. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10, d14, d16
    1: (1.91, 3.0, 15.27, 5.989015),
    2: (26.73, 13.02, 2.0, 68.660974),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (11.738, -0.00013109, -1.999e-06, 8.9861e-08, -3.0803e-09),
    14: (0.0, 4.8874e-05, 8.1531e-08, -1.3529e-09, 1.2217e-10),
    16: (0.0, -5.7629e-05, 1.4892e-07, -4.7057e-10, 4.0782e-13),
}  # fmt: skip


def rows(d4, d10, d14, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (-172.851, 1.2, 1.65867),  # 1
        (19.256, 0.62, None),
        (20.212, 5.0, 1.68122),
        (-98.243, d4, None),
        (-138.689, 1.0, 1.881),  # 5
        (28.984, 1.83, 1.847),
        (211.096, 0.64, None),
        (16.293, 2.12, 1.60613),
        (127.348, 0.6, None),
        (0.0, d10, None),  # 10
        (-40.161, 1.0, 1.85149),
        (46.937, 2.15, None),
        (49.843, 5.0, 1.487),
        (-9.724, d14, None),
        (-13.556, 1.75, 1.67706),  # 15
        (110.0, d16, None),  # 16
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
print(json.dumps(out))
