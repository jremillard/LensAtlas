"""Wide projector lens 11.61 mm, embodiment 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.58  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 2.35775e-05, -3.85714e-08, 5.14722e-11, -2.14256e-14),
    2: (0.0, 1.87132e-05, -6.03735e-08, 1.18156e-10, -9.0021e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (176.21, 4.0, 1.4918),  # 1
    (49.914, 5.39, None),
    (42.878, 2.8, 1.58913),
    (15.318, 10.42, None),
    (-70.231, 2.4, 1.48749),  # 5
    (18.492, 2.06, None),
    (20.437, 5.45, 1.7495),
    (-4480.022, 4.84, None),
    (22.762, 1.8, 1.58913),
    (11.259, 2.84, None),  # 10
    (16.79, 2.74, 1.78472),
    (41.647, 4.06, None),
    (0.0, 0.44, None),
    (-108.605, 10.0, 1.48749),
    (-15.904, 1.72, None),  # 15
    (-18.371, 1.9, 1.84666),
    (24.354, 7.77, 1.497),
    (-20.843, 0.25, None),
    (53.385, 6.46, 1.497),
    (-36.713, 0.2, None),  # 20
    (64.207, 4.38, 1.84666),
    (-103.247, 3.5, None),
    (0.0, 26.0, 1.5168),
    (0.0, 1.0, None),
    (0.0, 3.0, 1.48749),  # 25
    (0.0, 2.67, None),  # 26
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
