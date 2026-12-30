"""Telephoto lens, 3 elements, 26.9 mm, f/3.54. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-8.1729, 0.0013608, 0.0018347, -0.0004797, 6.1214e-05, -3.9533e-06, 5.9751e-08, 7.96e-09, -4.8566e-10, 8.6156e-12),
    2: (-99.0, 0.00042261, 0.0027887, -0.00072733, 9.7176e-05, -6.8477e-06, 1.6271e-07, 9.2346e-09, -7.0099e-10, 1.3418e-11),
    4: (-3.4073, 0.00069822, 0.00080484, -0.00025955, 4.4356e-05, -4.6927e-06, 3.1583e-07, -1.3172e-08, 3.1023e-10, -3.154e-12),
    5: (-1.0743, -0.0033872, 0.00067372, -0.00020064, 4.1011e-05, -5.3866e-06, 4.54e-07, -2.374e-08, 6.9948e-10, -8.8617e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (101.8172, 0.3005, 1.546),  # 1
    (85.722, 0.7787, None),
    (0.0, 0.025, None),
    (4.3729, 1.5809, 1.666),
    (3.0136, 1.3423, None),  # 5
    (11.5728, 1.1726, 1.642),
    (-23.2066, 5.4436, None),
    (0.0, 0.21, 1.517),
    (0.0, 18.554585, None),  # 9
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
