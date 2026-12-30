"""Projection lens for a television tube, 78.7 mm, F/1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -5.104e-07, -4.117e-10, 2.031e-14, 5.341e-17, 1.742e-20, -1.7e-22),
    2: (0.0, 2.855e-07, -1.463e-11, 1.566e-13, 5.37e-17, -1.997e-19, -5.61e-23),
    3: (-1.0, 4.013e-07, -8.469e-11, 3.911e-13, -2.213e-17, -1.322e-19, 5.739e-23),
    4: (-1.0, 3.167e-07, -2.928e-10, 4.604e-13, 1.383e-17, -2.322e-19, 9.63e-23),
    5: (0.01, -2.972e-06, 2.339e-09, -1.192e-12, 2.717e-15, -4.724e-18, 2.666e-21),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (66.255, 8.0, 1.491),  # 1
    (191.051, 31.649, None),
    (77.116, 19.0, 1.491),
    (-82.903, 40.248, None),
    (-36.972, 2.0, 1.491),  # 5
    (0.0, 7.354697, None),  # 6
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
