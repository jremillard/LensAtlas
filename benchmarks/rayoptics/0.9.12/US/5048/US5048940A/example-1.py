"""Projection television lens with liquid cooling, 136.04 mm F/1.2, example 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 543.0  # nm
STOP = 7  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, -7.3581e-07, -3.665e-11, 8.494e-16, -1.6146e-18),
    11: (0.0, -6.23466e-07, 2.01301e-11, 6.3016e-14, -1.17301e-17),
    12: (0.593475, -7.1072e-07, 2.96041e-10, 1.39995e-13, -4.62997e-17),
    13: (4.8243, 2.5996e-07, 5.7465e-11, 1.06246e-13, -1.60195e-17),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (247.948, 14.5, 1.71641),  # 1
    (-546.392, 1.0, None),
    (89.614, 15.0, 1.69686),
    (208.355, 10.5, None),
    (-1240.869, 4.0, 1.7049),  # 5
    (80.252, 56.0, None),
    (106.064, 26.0, 1.59161),
    (-106.005, 3.5, 1.62443),
    (-227.343, 36.5, None),
    (570.401, 7.5, 1.49425),  # 10
    (-234.462, 23.73, None),
    (-107.275, 5.0, 1.49425),
    (-171.011, 7.84, None),
    (-218.627, 3.2, 1.62443),
    (0.0, 15.8, 1.41),  # 15
    (0.0, 12.47, 1.5423),  # 16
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
