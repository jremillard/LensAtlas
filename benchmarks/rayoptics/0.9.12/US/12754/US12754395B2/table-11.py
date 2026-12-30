"""Camera lens, 6 elements, 15 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.75  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0831856, -2.6e-05, -6.9e-05, -2e-06, -3e-06, -4.85705e-07, -4.51555e-08, 2.28756e-09, 6.27507e-10, -6.45896e-10),
    2: (-99.0, 6.5e-05, -7.9e-05, -2.4e-05, -4e-06, -1e-06, -1.08849e-07, -1.59434e-08, 4.16006e-11, 1.81432e-09),
    3: (1.54423, 0.00179253, 0.000380865, 7.3e-05, 3e-06, -2e-06, -3.76756e-07, -1.16202e-08, 3.58556e-09, 6.93709e-09),
    4: (99.0, -0.000889934, -1.2e-05, 4e-06, 3e-06, 7.29797e-08, -5.54296e-08, -1.80675e-08, 8.87599e-10, 3.80255e-09),
    5: (99.0, -0.00135458, -0.000403572, -8.8e-05, -1.6e-05, -4e-06, 1e-06, 1.72328e-07, 5.37023e-08, -1.88469e-08),
    6: (-3.21601, 0.000223982, 1.6e-05, -2e-05, -4e-06, -1e-06, -3.58854e-07, -9.35645e-08, -2.52621e-09, 1.44777e-08),
    7: (-99.0, 0.00133262, -0.000117093, -6.9e-05, -2.7e-05, 3e-06, -8e-06, 1.51875e-07, 1.30337e-07, 7.0311e-08),
    8: (-0.803955, -0.00125945, -3.6e-05, 3.5e-05, 1e-05, -1.2e-05, 1e-06, -1e-06, 4.08537e-07, 2.86677e-08),
    9: (2.1027, 0.000437157, 0.000245883, 0.000182212, 0.000111455, 8.2e-05, 3e-06, 4.35567e-07, 5.98304e-08, 5.72158e-08),
    10: (-7.40844, 0.00104368, -5.7e-05, -0.000130987, -0.000113031, 0.000123886, 4e-06, 1e-06, 1e-06, 2.8971e-07),
    11: (7.88681, -0.00313836, -0.00152324, -0.000249639, -1.1e-05, -1.7e-05, -1e-06, -1.24398e-07, -4.00617e-07, -3.11855e-07),
    12: (99.0, -0.00832453, -0.000467965, -0.00046328, 0.000231124, -3.7196e-05, -9.47222e-06, 1.67607e-06, 7.40135e-07, -1.56542e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (4.1485, 1.4189, 1.537),  # 1
    (88.4995, 0.458, None),
    (-5.8242, 0.5, 1.644),
    (-220.7476, 0.4135, None),
    (-114.8086, 0.5069, 1.537),  # 5
    (-4.9122, 1.4413, None),
    (484.013, 0.5519, 1.57),
    (4.0639, 0.3, None),
    (7.602, 0.6519, 1.667),
    (-10.9056, 0.7649, None),  # 10
    (-5.391, 0.8, 1.644),
    (788.5557, 3.2498, None),
    (0.0, 0.11, 1.517),
    (0.0, 2.7978, None),  # 14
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
