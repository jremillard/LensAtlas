"""Zoom lens, 8 elements, 30.86 to 87.5 mm, f/4.6 to 10.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d12, d16
    1: (10.2, 6.59274),
    2: (2.9, 33.884987),
    3: (0.82, 55.985928),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0, 9.86757e-05, 7.76743e-07, 5.96621e-09, -4.81533e-12),
}  # fmt: skip


def rows(d12, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (15.049, 1.53, 1.712995),  # 1
        (51.417, 0.75, None),
        (-17.189, 1.5, 1.806098),
        (18.285, 0.41, None),
        (60.465, 1.99, 1.701536),  # 5
        (-16.269, 0.2, None),
        (59.375, 2.14, 1.48749),
        (-17.45, 0.9, 1.882997),
        (-33.825, 1.08, None),
        (0.0, 1.0, None),  # 10
        (-53.65, 1.68, 1.51633),
        (-12.99, d12, None),
        (-98.172, 2.71, 1.58306),
        (-43.218, 4.32, None),
        (-8.88, 1.2, 1.712995),  # 15
        (-36.615, d16, None),  # 16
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
