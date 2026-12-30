"""Zoom lens, 6 elements, 39.3 to 87.3 mm, f/3.9 to 7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8, d12
    1: (2.0, 13.12, 7.065338),
    2: (5.5, 8.172, 21.478383),
    3: (10.0, 4.3, 40.580932),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.00582, -8.3604e-07, -6.8614e-09, -6.4454e-10, 0.0, 0.0),
    5: (2.0305, -1.3069e-05, 3.5743e-07, -1.19422e-08, 2.7e-17, 0.0),
    8: (-1.99951, -8.9316e-07, 2.8996e-08, 2.8778e-09, -1.2116e-11, -4.9386e-13),
    9: (-1.068561, -6.8634e-06, 3.8098e-07, 5.9081e-09, -1.1493e-10, 5.3816e-13),
    10: (-14.671, -2.0164e-05, 4.2152e-07, -5.2507e-10, -1.6393e-11, 6.5682e-14),
    11: (0.2703, -3.7698e-06, 3.9939e-08, 2.3294e-10, -2.1757e-12, 0.0),
}  # fmt: skip


def rows(d4, d8, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (14.339, 2.6, 1.5168),  # 1
        (31.075, 2.4, None),
        (-52.455, 1.7, 1.84666),
        (-68.541, d4, None),
        (-25.821, 3.3, 1.8335),  # 5
        (-38.835, 5.0, None),
        (40.335, 2.801, 1.5168),
        (-19.989, d8, None),
        (-13.143, 1.5, 1.713),
        (355.254, 1.8, None),  # 10
        (-374.134, 2.3, 1.62004),
        (-55.723, d12, None),  # 12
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
