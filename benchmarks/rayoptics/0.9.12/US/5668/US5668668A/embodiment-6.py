"""Zoom lens, 10 elements, 25.5 to 48.8 mm, f/4.14 to 5.57. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d11, d20
    1: (30.70235, 4.4886, 46.976141),
    2: (14.23426, 12.19658, 55.736162),
    3: (0.97971, 11.98281, 69.204284),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.0813, -7.5e-06, -1.0998e-08, -9.0408e-12, -1.6277e-13),
}  # fmt: skip


def rows(d8, d11, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (208.6765, 3.0, 1.603),  # 1
        (-623.7782, 0.0548, None),
        (210.5357, 2.5, 1.603),
        (19.9725, 5.5, None),
        (42.5624, 1.2, 1.79668),  # 5
        (20.4141, 5.6, None),
        (24.8382, 4.0, 1.73038),
        (53.0935, d8, None),
        (1084.4533, 1.6, 1.67025),
        (-27.9749, 0.7, 1.79504),  # 10
        (-45.7106, d11, None),
        (0.0, 0.2, None),
        (16.7266, 3.0018, 1.65128),
        (41.3336, 1.2876, None),
        (-45.91, 6.1272, 1.74),  # 15
        (22.3961, 1.769, None),
        (90.042, 3.6026, 1.51823),
        (-21.8614, 0.8623, None),
        (457.3628, 4.043, 1.58144),
        (-77.1791, d20, None),  # 20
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
