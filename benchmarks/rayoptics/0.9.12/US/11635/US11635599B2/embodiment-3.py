"""Infrared projection lens, 3 elements, 4.45 mm, f/2.87. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (-0.5174, 0.0027283, 0.6438, -0.84914, -5.3409, 26.592, -42.849, 25.037),
    4: (-142.59, 1.0475, -2.4361, -3.5446, 39.642, 55.589, -671.6, 1086.8),
    5: (-100.02, -1.4478, -2.4562, 17.514, -93.176, 1559.6, -13300.0, 30163.0),
    6: (-0.30743, -1.3844, -21.504, 220.0, 2147.7, -30214.0, -71300.0, 1289100.0),
    7: (11.212, -0.019589, 2.2048, -49.48, 438.33, -1953.2, 4290.7, -3420.9),
    8: (-0.36286, -0.088048, 0.39362, -6.3256, 23.498, -25.256, -59.182, 112.48),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.43, None),  # 1
    (0.0, -0.43, None),
    (0.898, 0.749, 1.62),
    (2.339, 0.656, None),
    (2.721, 0.229, 1.62),  # 5
    (0.398, 0.646, None),
    (-2.032, 0.541, 1.62),
    (-0.701, 0.5, None),  # 8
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
