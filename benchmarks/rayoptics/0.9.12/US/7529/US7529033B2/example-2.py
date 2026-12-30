"""Projection lens, 16 elements, focal length 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12
    1: (-0.2, -0.012921, 0.0067589, -0.00052319, -9.6044e-05, 2.0035e-05, -9.1115e-07, -6.8598e-08, 8.0377e-09, -2.1356e-10, 4.6056e-14),
    2: (-3.7978, -0.013389, 0.0060856, -0.00045776, -6.2007e-06, -1.3316e-06, -6.2335e-07, 1.4616e-07, 4.876e-09, -1.955e-09, 8.4103e-11),
    21: (0.0, 0.0, 0.0069673, 0.00094592, 5.0206e-05, -3.7915e-05, -5.0932e-05, 2.119e-06, 4.0202e-06, 0.0, 0.0),
    22: (0.0, 0.0, 0.0080342, 0.001223, 0.00023494, -7.2712e-05, -3.3338e-05, 3.7802e-06, 5.7136e-06, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-15.4481, 1.5, 1.491),  # 1
    (-830.0043, 1.7938, None),
    (13.5729, 0.7168, 1.83493),
    (6.4498, 1.7778, None),
    (13.0918, 0.672, 1.7729),  # 5
    (4.7915, 2.813, None),
    (-11.9303, 0.56, 1.73731),
    (19.9722, 0.5525, None),
    (-63.7237, 0.4502, 1.48749),
    (7.9236, 3.5564, 1.74073),  # 10
    (-4.9776, 0.4032, 1.835),
    (-39.303, 6.8825, None),
    (69.2531, 0.5955, 1.83496),
    (-67.2962, 11.9359, None),
    (0.0, 3.6218, None),  # 15
    (0.0, 3.933, None),
    (4.9323, 1.6299, 1.62982),
    (-3.6153, 0.3808, 1.835),
    (5.2658, 2.1335, 1.497),
    (-4.1121, 0.0537, None),  # 20
    (-5.4522, 0.7844, 1.51007),
    (-7.1339, 0.2966, None),
    (36.1271, 1.3441, 1.48749),
    (-3.4461, 0.2352, 1.835),
    (4.2232, 1.3343, 1.497),  # 25
    (-34.1077, 0.117, None),
    (10.9568, 1.9228, 1.497),
    (-4.2332, 1.4179, None),
    (0.0, 4.9839, 1.58913),
    (0.0, 5.0063, 1.5168),  # 30
    (0.0, 0.0004997452, None),  # 31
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
