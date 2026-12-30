"""Projection lens, 6 elements, 11.4 mm, f/1.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.57  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (6.3972, 0.00069066, -1.1468e-05, 2.4488e-07, -2.5913e-09, 1.4982e-11),
    2: (2.6989, 0.00044014, -5.2109e-07, 3.7665e-07, 0.0, 0.0),
    3: (-1.102, -1.6542e-05, 7.2403e-06, 4.8321e-07, 0.0, 0.0),
    4: (-1.5775, 0.00021374, 1.0688e-05, 5.8529e-07, 0.0, 0.0),
    9: (-15.124, -6.4975e-05, 2.6856e-07, -5.452e-09, -7.4682e-11, 3.4106e-14),
    10: (0.087978, 0.00013607, 3.3736e-07, 8.4816e-09, 1.0038e-11, 1.3157e-13),
    11: (0.027252, 5.195e-05, -2.3653e-07, -1.6078e-09, -2.571e-12, -6.7751e-13),
    12: (-68.87, 3.1248e-05, -4.4628e-07, -8.3732e-09, -7.4906e-11, 6.8017e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (20.883, 3.948, 1.53116),  # 1
    (11.099, 0.1, None),
    (5.273, 2.2, 1.84666),
    (5.35, 3.536, None),
    (0.0, 2.334, None),  # 5
    (-5.071, 1.2, 1.84666),
    (146.441, 3.461, 1.816),
    (-9.037, 0.1, None),
    (29.406, 4.716, 1.53116),
    (-9.545, 0.1, None),  # 10
    (17.466, 3.875, 1.53116),
    (-437.397, 0.4, None),
    (0.0, 13.0, 1.7433),
    (0.0, 0.5, None),
    (0.0, 1.1, 1.5),  # 15
    (0.0, 0.3, None),  # 16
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
