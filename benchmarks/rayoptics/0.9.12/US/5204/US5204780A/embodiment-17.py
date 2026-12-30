"""Reproduction lens, 3 elements, 180 mm, f/10. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 361.512  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    4: (0.0, 2.3755e-06, 4.5129e-09, 1.052e-16, 5.3787e-18, -4.2574e-15, 8.2913e-17, 4.0424e-19),
    6: (0.0, -4.6571e-06, 7.9477e-08, -1.2881e-09, 7.4208e-12, 1.3712e-19, -9.3002e-17, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (30.52, 6.3, 1.762),  # 1
    (101.79, 2.0, None),
    (401.88, 2.5, 1.584),
    (24.85, 12.13, None),
    (3839.51, 4.81, 1.4914),  # 5
    (-71.24, 332.663246, None),  # 6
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["m"] = abs(magnification(lens))
print(json.dumps(out))
