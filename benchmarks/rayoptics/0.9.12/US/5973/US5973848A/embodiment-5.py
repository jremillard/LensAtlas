"""Projection lens, 9 elements, 20.06 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (27.099756, 6.30158e-06, -4.79976e-09, 2.95832e-12, -4.17643e-16),
    2: (9.456317, 5.99491e-06, -7.56318e-09, 6.8271e-12, -2.17979e-15),
    17: (-29.508077, 5.57801e-06, -1.69219e-08, -6.53153e-12, 1.35063e-14),
    18: (30.0, 7.78203e-06, -1.05712e-08, -7.71268e-12, 1.46458e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (200.38649, 6.5, 1.49091),  # 1
    (165.43377, 0.3, None),
    (79.64856, 2.0, 1.744),
    (34.1241, 6.02, None),
    (63.80568, 2.0, 1.713),  # 5
    (41.19482, 2.99, None),
    (66.05494, 2.0, 1.56384),
    (38.54791, 55.0, None),
    (41.34907, 3.5, 1.71736),
    (-1315.30505, 3.05, None),  # 10
    (0.0, 25.6, None),
    (-29.1936, 2.41, 1.78472),
    (31.93897, 12.85, 1.6968),
    (-56.76985, 0.5, None),
    (48.11803, 15.0, 1.63854),  # 15
    (-69.68377, 0.3, None),
    (88.42674, 2.82, 1.49091),
    (700.45438, 6.0, None),
    (0.0, 38.0, 1.5168),
    (0.0, 9.147179, None),  # 20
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
