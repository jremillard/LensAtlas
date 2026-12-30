"""Zoom lens, 5 elements, 28.84 to 82.59 mm, f/4.1 to 9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d7, d9, d11
    1: (8.0, 1.69, 0.67, 17.33, 6.687116),
    2: (15.93, 6.52, 6.31, 0.53, 42.198547),
    3: (0.8, 6.97, 9.53, 0.93, 64.765958),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (5.916, -2.317e-05, 1.248e-07, -1.129e-08),
    9: (-1.654, -4.728e-05, 3.065e-09, 2.003e-10),
    10: (0.6679, 4.738e-06, 9.728e-08, 1.586e-10),
}  # fmt: skip


def rows(d2, d4, d7, d9, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (-91.64, 1.3, 1.497),  # 1
        (32.58, d2, None),
        (13.99, 2.5, 1.618),
        (149.34, d4, None),
        (0.0, 4.05, None),  # 5
        (-20.75, 2.8, 1.80518),
        (-128.0, d7, None),
        (-3864.74, 4.5, 1.7725),
        (-16.22, d9, None),
        (-19.92, 1.8, 1.65844),  # 10
        (-148.2, d11, None),  # 11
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
