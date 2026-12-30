"""Miniature camera lens, 6 elements, 4.141 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.546, -0.0229, -0.000767, -0.0568, 0.0804, -0.0366),
    3: (0.0, -0.0998, 0.0809, 0.0127, 0.0678, -0.0559),
    4: (0.0, -0.0731, 0.0843, 0.118, -0.0979, 0.00149),
    5: (-14.8, 0.0321, -0.101, -0.0342, 0.131, -0.0602),
    6: (-37.7, 0.0814, -0.163, 0.0479, 0.152, -0.0653),
    7: (13.0, -0.0113, -0.0818, 0.126, -0.0384, 0.00479),
    8: (0.0, -0.105, 0.0359, -0.0859, 0.276, -0.194),
    9: (0.0, -0.0319, -0.0204, -0.00124, 0.139, -0.08),
    10: (0.0, 0.227, -0.4, 0.298, -0.108, 0.0123),
    11: (-4.16, 0.201, -0.313, 0.21, -0.0719, 0.00972),
    12: (-263.0, -0.102, -0.0394, 0.041, -0.00953, 0.000715),
    13: (-9.73, -0.0569, 0.011, -0.00205, 0.000202, -6.41e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0, None),  # 1
    (1.648, 0.377, 1.5441),
    (3.662, 0.093, None),
    (3.309, 0.458, 1.5441),
    (-5.055, 0.08, None),  # 5
    (-5.26, 0.205, 1.6398),
    (3.603, 0.223, None),
    (15.574, 0.429, 1.6398),
    (-5.84, 0.446, None),
    (-2.448, 0.346, 1.6398),  # 10
    (-2.685, 0.194, None),
    (7.975, 0.84, 1.5343),
    (1.775, 0.161, None),
    (0.0, 0.27, 1.5168),
    (0.0, 0.58, None),  # 15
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
