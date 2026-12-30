"""Zoom lens, embodiment 7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d9
    1: (11.521, 10.83266),
    2: (7.413, 21.71385),
    3: (2.96, 43.83135),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -0.00016777, -3.2082e-07, -4.8004e-08, 6.5184e-10, -2.6099e-12),
    6: (0.0, 0.00010856, -1.4254e-06, 7.8421e-08, -1.1772e-09, 7.8719e-12),
}  # fmt: skip


def rows(d5, d9):
    """Surfaces 1 to 9: radius (0 is flat), thickness, index."""
    return [
        (26.709, 2.016, 1.5834),  # 1
        (14.987, 4.5, None),
        (57.457, 4.331, 1.48749),
        (-10.977, 2.051, None),
        (0.0, d5, None),  # 5
        (-25.622, 3.0, 1.5834),
        (-15.175, 3.25, None),
        (-8.999, 1.0, 1.70154),
        (-33.232, d9, None),  # 9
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
