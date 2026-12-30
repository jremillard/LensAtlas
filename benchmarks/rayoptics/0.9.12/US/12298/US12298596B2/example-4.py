"""Projection lens, 6 elements, 16.451 mm, f/1.440. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.82  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-36.586, 8.3859e-06, -1.25255e-07, 8.38134e-10, -6.27076e-12, 5.22779e-14, -2.63751e-16, 5.16949e-19),
    3: (-0.550533, -8.25846e-06, -1.02974e-06, 2.98989e-08, -5.96851e-10, 6.68429e-12, -3.92311e-14, 9.31637e-17),
    11: (0.0, -7.55976e-06, -3.58349e-09, 6.05734e-10, -7.72729e-13, -6.63075e-15, 1.3556e-20, -7.26887e-24),
    12: (0.0, 1.70243e-05, 4.71389e-08, 2.47509e-10, 1.81113e-12, -8.2922e-15, -2.47331e-20, -1.84534e-22),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0, None),  # 1
    (57.54, 2.0, 1.5251),
    (10.41, 18.09031, None),
    (0.0, 13.713, None),
    (67.54, 5.0, 1.9037),  # 5
    (-58.53, 13.52032, None),
    (0.0, 0.5, None),
    (36.98, 6.261, 1.497),
    (-31.95, 1.0, 1.859),
    (33.83, 4.204, None),  # 10
    (-103.82, 3.541, 1.5251),
    (-26.06, 6.852, None),
    (176.92, 5.369, 1.6204),
    (-26.13, 5.0, None),
    (0.0, 0.00019, None),  # 15
    (0.0, 26.5, 1.5168),
    (0.0, 4.51118, None),
    (0.0, -0.002, None),  # 18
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
