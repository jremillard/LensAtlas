"""Zoom lens, 5 elements, 7.21 to 20.4 mm, f/2.8 to 4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.36  # no value depends on it

POSITIONS = {  # d4, d5, d11
    1: (28.76, 12.233, 17.620359),
    2: (10.574, 8.181, 21.672217),
    3: (3.9, 1.1, 28.752932),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 6.0904e-05, 1.2875e-07, 4.7724e-10),
    11: (0.0, 8.3648e-05, 4.1216e-07, -6.61e-08),
}  # fmt: skip


def rows(d4, d5, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (-233.7665, 3.0, 1.49216),  # 1
        (7.8592, 4.619, None),
        (10.4222, 3.0, 1.5832),
        (13.9521, d4, None),
        (0.0, d5, None),  # 5
        (13.5633, 4.1711, 1.697),
        (-22.54, 2.34, None),
        (-8.6821, 1.2, 1.5832),
        (9.6628, 0.6199, None),
        (13.0467, 3.9981, 1.49216),  # 10
        (-8.2939, d11, None),  # 11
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
