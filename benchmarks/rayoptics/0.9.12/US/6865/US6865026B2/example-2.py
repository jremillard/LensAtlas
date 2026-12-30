"""Zoom lens, 5 elements, 6.01 to 12.077 mm, f/2.8 to 4.43. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.3  # no value depends on it

POSITIONS = {  # d6, d11, d13, d17
    1: (8.7, 4.3, 3.16, 0.9837543),
    2: (5.12, 9.42, 1.61, 0.9817809),
    3: (1.46, 14.34, 0.37, 0.9744065),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 0.00124207, -1.46468e-05, 3.63201e-06, 0.0),
    6: (0.0, 0.00114608, -2.9836e-05, 6.98137e-06, 0.0),
    8: (0.0, -0.00123629, -0.00010145, 6.25603e-06, -1.13189e-06),
    9: (0.0, -0.000548829, -8.02445e-05, 1.81128e-07, -4.99203e-07),
    13: (0.0, 0.000776316, 9.12348e-08, -1.7408e-07, 0.0),
}  # fmt: skip


def rows(d6, d11, d13, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (0.0, 1.0, 1.497),  # 1
        (7.168, 2.16, None),
        (0.0, 12.5, 1.7859),
        (0.0, 0.1, None),
        (13.35, 1.2, 1.58423),  # 5
        (14.266, d6, None),
        (0.0, 0.5, None),
        (5.505, 2.42, 1.7433),
        (-17.881, 0.13, None),
        (11.191, 0.95, 1.78472),  # 10
        (3.725, d11, None),
        (-92.855, 1.74, 1.51633),
        (-8.024, d13, None),
        (0.0, 1.44, 1.54771),
        (0.0, 0.8, None),  # 15
        (0.0, 0.8, 1.51633),
        (0.0, d17, None),  # 17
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
