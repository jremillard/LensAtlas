"""Miniature camera lens, 6 elements, 2.12 mm, f/2.03. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-10000000000.0, 0.13, -0.0772, 0.0241, 9.48e-05, -4.45e-05, -0.00109),
    2: (-10000000000.0, 0.054, -0.0652, 0.0426, 0.0763, -0.055, -0.00725),
    3: (1.01, -0.309, -0.172, 0.781, -0.693, 0.738, 2.54e-08),
    4: (5.07, -0.44, -0.832, 3.53, -8.63, -3.42, -0.851),
    6: (-28.2, -0.0885, 0.283, -4.22, 12.3, -0.114, 1.94e-10),
    7: (-1.04, -0.113, -1.08, 2.4, -3.18, -1.7, 1.74),
    8: (39.9, -0.265, -0.312, 1.52, -0.627, -0.212, 0.426),
    9: (-97.1, -0.14, -0.0257, 0.079, 0.0704, 0.0514, 0.034),
    10: (-27.0, 0.0256, 0.0355, -0.129, 0.119, -0.0733, 0.0215),
    11: (-0.747, 0.316, -0.257, 0.269, -0.00821, -0.0818, 0.0216),
    12: (-58.5, -0.186, 0.0626, 0.00317, -0.00144, -0.000797, 0.000162),
    13: (-4.58, -0.144, 0.0805, -0.0316, 0.00637, -0.000396, -1.78e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-18.891, 0.54, 1.54),  # 1
    (-13.074, 0.03, None),
    (1.388, 0.342, 1.636),
    (1.358, 0.135, None),
    (0.0, 0.004, None),  # 5
    (9.789, 0.449, 1.545),
    (-1.592, 0.03, None),
    (-4.736, 0.242, 1.64),
    (4.51, 0.21, None),
    (-26.303, 0.767, 1.545),  # 10
    (-0.818, 0.364, None),
    (2.191, 0.305, 1.553),
    (0.677, 0.322, None),
    (0.0, 0.11, 1.517),
    (0.0, 0.4, None),  # 15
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
