"""Document scanner lens, 6 elements, 27 mm, f/4.5, 0.111 times. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it
DISTANCE = 267.92  # of the object

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    1: (-0.0487, -0.0001779, 6.039e-05, 7.14e-06, -5.379e-07, -1.18e-07, -1.993e-09, 1.224e-09, -4.427e-11),
    2: (-0.0001, -0.0003137, 0.0001885, 2.556e-06, -1.013e-08, 4.292e-08, -2.05e-08, -5.041e-09, 1.053e-09),
    7: (-2.0, 0.0003122, -0.0003263, 0.0001117, 1.984e-05, -1.256e-06, -2.637e-06, -8.595e-07, 3.413e-07),
    8: (-2.0, 0.0002075, -0.0002596, 5.192e-05, 1.587e-06, -1.203e-06, -3.39e-07, -3.308e-08, 2.713e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (13.68, 1.97, 1.58364),  # 1
    (10.15, 1.6, None),
    (12.62, 4.02, 1.83481),
    (-91.82, 0.86, 1.69895),
    (10.24, 2.85, None),  # 5
    (0.0, 0.0, None),
    (14.02, 2.26, 1.53112),
    (23.67, 1.18, None),
    (48.77, 7.56, 1.83481),
    (-12.47, 2.63, None),  # 10
    (-8.45, 1.07, 1.68893),
    (-42.83, 15.92261, None),  # 12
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
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
out["m"] = magnification(lens)
print(json.dumps(out))
