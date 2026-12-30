"""Projection lens, 7 elements, 35 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    13: (-1.0, -3.5023e-07, 8.9364e-11, 2.1011e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (11.06, 3.28, 1.58913),  # 1
    (19.328, 1.16, 1.60342),
    (9.963, 0.68, None),
    (19.338, 1.62, 1.58913),
    (45.022, 0.48, None),  # 5
    (0.0, 3.15, None),
    (-172.86, 6.9, 1.53172),
    (-14.169, 1.45, 1.78472),
    (-73.544, 0.48, None),
    (-1277.17, 6.05, 1.51633),  # 10
    (-31.768, 16.36, None),
    (0.0, 1.93, 1.49176),
    (-16.909, 9.870037, None),  # 13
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
