"""Miniature camera lens, 6 elements, 2.07 mm, f/1.95. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.1  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-403.0, 0.143, -0.0672, 0.0265, -0.0144, -0.00319, 0.00018),
    2: (-1250.0, 0.198, -0.122, -0.0343, 0.0665, -0.125, 0.0846),
    3: (3.02, -0.164, -0.563, 0.492, -0.358, 0.661, -0.512),
    4: (9.3, -0.421, -0.686, 2.04, -3.54, -3.42, -0.851),
    6: (-24.0, -0.139, -0.326, -0.989, 4.79, -0.114, 1.68e-08),
    7: (-31.8, -0.473, -0.454, 0.654, 1.17, -1.7, 1.74),
    8: (69.8, -0.0548, -1.69, 4.36, -2.62, -0.661, 0.426),
    9: (0.0, -0.267, -0.121, 0.871, -1.34, 1.13, -0.429),
    10: (0.0, -0.0182, 0.00291, -0.0427, 0.0908, -0.0767, 0.022),
    11: (-0.805, 0.455, -0.433, 0.339, -0.0389, -0.0419, 0.00739),
    12: (-2020.0, -0.146, 0.0401, 0.00831, -0.00234, -0.000606, 0.000167),
    13: (-5.23, -0.118, 0.066, -0.0296, 0.00781, -0.00107, 6.13e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-9.185, 0.355, 1.545),  # 1
    (-9.653, 0.13, None),
    (1.553, 0.304, 1.545),
    (1.887, 0.098, None),
    (0.0, 0.108, None),  # 5
    (6.13, 0.399, 1.545),
    (-1.808, 0.058, None),
    (-6.457, 0.2, 1.651),
    (3.258, 0.304, None),
    (35.669, 0.661, 1.545),  # 10
    (-0.765, 0.274, None),
    (4.044, 0.34, 1.535),
    (0.678, 0.318, None),
    (0.0, 0.11, 1.517),
    (0.0, 0.361, None),  # 15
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
