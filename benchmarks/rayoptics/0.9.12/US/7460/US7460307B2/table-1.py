"""Projection lens, 9 elements, 8.81 mm, f/2.38. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.44  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (33.0106, 5.30775e-06, -1.59846e-08, 1.59763e-11, -9.85691e-15),
    4: (-1.3367, 1.13664e-05, -2.96646e-08, -1.48589e-11, 3.04707e-14),
    8: (-9.9633, 3.17019e-06, 1.0717e-08, -7.32532e-10, 6.05546e-12),
    9: (-44.1454, 4.2009e-05, 1.98716e-07, -6.57898e-10, -2.18831e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (51.964, 3.0, 1.60311),  # 1
    (25.777, 12.98, None),
    (162.101, 6.0, 1.525),
    (17.042, 69.57, None),
    (30.144, 2.48, 1.72825),  # 5
    (310.077, 1.7, None),
    (0.0, 13.18, None),
    (-32.453, 3.0, 1.525),
    (-48.377, 2.54, None),
    (-40.687, 1.0, 1.8045),  # 10
    (48.157, 5.35, 1.497),
    (-21.053, 0.2, None),
    (-122.495, 1.2, 1.80518),
    (42.646, 6.25, 1.497),
    (-36.059, 0.2, None),  # 15
    (87.503, 7.4, 1.497),
    (-25.669, 0.9, None),
    (0.0, 30.0, 1.51633),
    (0.0, 9.100808, None),  # 19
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
