"""Zoom lens, 7 elements, 5.49 to 16.18 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.27  # no value depends on it

POSITIONS = {  # d4, d11, d13, d15
    1: (16.12, 3.93, 4.2, 0.947612),
    2: (5.84, 11.43, 3.82, 0.941235),
    3: (2.43, 19.83, 2.53, 0.948788),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-1.84876, 0.001105, -1.66493e-05, 5.132e-07, -2.00144e-08, 3.39222e-10),
    6: (-0.126047, -0.000289482, -9.34418e-06, 1.07843e-07, -3.76119e-08, 0.0),
}  # fmt: skip


def rows(d4, d11, d13, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (206.343, 1.4, 1.80238),  # 1
        (4.841, 1.87, None),
        (9.75, 2.0, 1.84666),
        (49.125, d4, None),
        (0.0, 0.7, None),  # 5
        (4.564, 2.0, 1.7433),
        (10.675, 0.8, 1.69895),
        (3.878, 0.72, None),
        (10.459, 0.5, 1.84666),
        (6.339, 1.8, 1.60311),  # 10
        (-19.132, d11, None),
        (14.948, 1.4, 1.48749),
        (-48.563, d13, None),
        (0.0, 2.82, 1.51633),
        (0.0, d15, None),  # 15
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
