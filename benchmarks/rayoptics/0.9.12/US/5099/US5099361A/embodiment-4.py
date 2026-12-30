"""Projection lens, 11 elements, 49.94 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.0230105, 2.511178e-08, -1.943356e-11, -3.619595e-15, 8.095271e-19),
    4: (0.03295092, -4.594244e-08, 7.461787e-11, 4.135199e-13, -3.071122e-16),
    17: (25.04243, 1.782731e-07, -1.529465e-12, 2.164382e-14, -7.725707e-18),
    18: (10.32711, -2.772488e-07, 1.544648e-10, 2.193979e-14, -1.042978e-17),
    20: (-5.525461, -1.231838e-07, 8.516421e-11, 1.510178e-14, 1.229936e-19),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (146.163, 8.4, 1.51825),  # 1
    (0.0, 5.18, None),
    (49.67, 6.0, 1.51825),
    (29.101, 9.39, None),
    (937.536, 2.21, 1.52555),  # 5
    (28.141, 18.76, None),
    (74.902, 17.33, 1.85503),
    (-372.104, 6.68, None),
    (271.686, 17.77, 1.79013),
    (-25.786, 2.0, 1.76169),  # 10
    (74.081, 4.62, None),
    (-81.511, 4.5, 1.77622),
    (-43.199, 1.49, None),
    (204.097, 4.11, 1.79196),
    (-122.218, 33.6, None),  # 15
    (-49.674, 2.66, 1.62059),
    (303.305, 6.11, None),
    (-310.381, 10.7, 1.68083),
    (-54.486, 0.25, None),
    (275.356, 11.05, 1.77622),  # 20
    (-108.456, 6.7, None),
    (0.0, 43.3, 1.51825),
    (0.0, 0.09536787, None),  # 23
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
