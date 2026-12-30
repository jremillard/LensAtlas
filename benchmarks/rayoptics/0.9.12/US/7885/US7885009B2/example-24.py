"""Projection lens, 8 elements, 6.3 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7  # not given in the patent
EPD = 0.31  # no value depends on it

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (0.7986, 0.013729, -0.0026533, -1.7033e-05, 5.1555e-05, 1.8965e-06, -8.4746e-07, -8.9919e-08, 2.8009e-09, 2.4766e-09, 3.2774e-10, 1.7242e-11, -1.773e-11, 9.3789e-13),
    2: (45612.0, 0.015484, -0.0036993, 0.0010665, -0.00015997, -1.6658e-05, 5.2724e-06, 9.7924e-07, -7.6163e-09, -2.607e-08, -1.0043e-10, 1.8972e-09, 6.6535e-10, -4.811e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-8.206, 1.6, 1.491),  # 1
    (-854.287, 2.5, None),
    (14.407, 2.0, 1.8467),
    (-26.255, 0.06, None),
    (-61.492, 0.8, 1.834),  # 5
    (4.34, 0.2, None),
    (6.109, 1.8, 1.575),
    (-54.407, 0.5, None),
    (-6.609, 4.0, 1.834),
    (-5.485, 2.2, None),  # 10
    (479.799, 0.8, 1.8467),
    (9.706, 3.0, 1.497),
    (-12.037, 0.1, None),
    (10.428, 3.2, 1.4875),
    (-40.991, 3.14, None),  # 15
    (0.0, 8.6, 1.9037),
    (0.0, 2.1, 1.5163),
    (0.0, -0.004318938, None),  # 18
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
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
