"""Zoom lens, 7 elements, 39.134 to 101.783 mm, f/4.6 to 9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d14
    1: (15.89, 6.9975),
    2: (7.63, 30.595683),
    3: (2.5, 68.714391),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-2.54784, 1.53201e-05, 6.92263e-08, 6.35961e-09, -4.0299e-11),
    10: (0.27493, -5.23876e-06, 1.82076e-08, -8.14736e-10, 3.28204e-12),
}  # fmt: skip


def rows(d8, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (16.996, 1.85, 1.62004),  # 1
        (32.61, 1.75, None),
        (-18.461, 1.5, 1.883),
        (24.818, 4.2, 1.58913),
        (-22.203, 0.92, None),  # 5
        (53.254, 3.78, 1.48749),
        (-15.164, 0.5, None),
        (0.0, d8, None),
        (-70.883, 3.03, 1.7859),
        (-20.945, 2.29, None),  # 10
        (-15.738, 1.5, 1.713),
        (756.482, 3.76, None),
        (-18.13, 1.8, 1.48749),
        (-50.979, d14, None),  # 14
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
