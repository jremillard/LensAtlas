"""Zoom lens, 10 elements, 2.85 to 9.81 mm, f/1.26 to 2.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.14  # no value depends on it

POSITIONS = {  # d7, d8, d17
    1: (19.32, 9.2, 0.5),
    2: (7.34, 3.27, 3.49),
    3: (0.5, 0.5, 9.15),
}

ASPHERES = {  # surface: K, A4, A6, A8
    9: (0.0, -0.000104562, -1.53475e-06, 1.43442e-08),
    10: (0.0, 0.000202866, -1.4773e-06, 3.16029e-08),
    17: (0.0, 8.47403e-06, 8.14422e-06, -4.39089e-07),
}  # fmt: skip


def rows(d7, d8, d17):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (21.637, 0.85, 1.83481),  # 1
        (7.455, 5.11, None),
        (-69.055, 0.8, 1.43875),
        (11.891, 3.09, None),
        (-15.802, 0.8, 1.43875),  # 5
        (11.37, 3.5, 1.6134),
        (-29.824, d7, None),
        (0.0, d8, None),
        (9.334, 3.5, 1.59522),
        (-25.868, 0.4, None),  # 10
        (-39.659, 0.5, 1.48749),
        (9.06, 3.5, 1.59522),
        (-20.728, 0.15, None),
        (46.948, 0.8, 1.834),
        (4.781, 5.5, 1.59522),  # 15
        (-5.898, 0.8, 1.6134),
        (-58.843, d17, None),
        (0.0, 2.78, 1.51633),
        (0.0, 3.4, None),
        (0.0, 0.5, None),  # 20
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
