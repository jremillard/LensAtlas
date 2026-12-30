"""Eyepiece, 6 elements, 20.56 mm, f/3.43. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (2.348008, -2.909788e-06, 1.792951e-07, -6.443225e-12, -1.759522e-12),
    6: (-103403.0, -1.853932e-05, 5.253922e-08, 2.677245e-10, -1.376774e-12),
    7: (270.7032, 8.009155e-05, 1.285392e-07, -1.897323e-09, 2.457604e-12),
    8: (-0.9728348, 0.0001226507, 2.40981e-08, -1.445618e-09, 1.652577e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 9.979119, None),  # 1
    (-152.34, 1.186106, 1.80518),
    (-169.6303, 5.560299, 1.883),
    (-25.68688, 0.2991265, None),
    (-69.80249, 1.216904, 1.84666),  # 5
    (-924.489, 0.299825, None),
    (384.7175, 1.199294, 1.78831),
    (-54.64118, 0.2981032, None),
    (28.77296, 15.89697, 1.883),
    (-44.5963, 1.253455, 1.9525),  # 10
    (25.10315, 8.052665, None),  # 11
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
