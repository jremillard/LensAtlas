"""Miniature camera lens, 6 elements, 4.32 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.3, -0.0017, -0.0286, 0.0259, -0.0279),
    2: (1.79, -0.0301, -0.00364, -0.0363, 0.0122),
    3: (0.0, -0.0308, -0.018, -0.0181, 0.00827),
    4: (-1.35, -0.0197, -0.0578, 0.0348, -0.0133),
    5: (0.0, -0.1563, 0.000818, 0.0157, 0.0146),
    6: (8.09, -0.1491, 0.0413, -0.0264, 0.0146),
    7: (-0.19, 0.154, -0.0496, 0.00345, -0.0011),
    8: (-0.89, 0.0358, 0.0262, -0.00954, 0.00056),
    9: (-1.33, -0.109, 0.0194, -0.00584, 0.00084),
    10: (-3.99, -0.0809, 0.0125, -0.00267, 0.000295),
    11: (-33.6, -0.115, 0.0168, 0.000338, -0.000131),
    12: (-8.87, -0.0586, 0.0106, -0.00092, 2.03e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.89, 0.49, 1.54),  # 1
    (6.34, 0.3, None),
    (-9.33, 0.48, 1.54),
    (-2.14, 0.04, None),
    (-35.57, 0.25, 1.64),  # 5
    (3.79, 0.55, None),
    (-2.27, 0.44, 1.64),
    (-2.11, 0.05, None),
    (3.2, 0.57, 1.64),
    (2.76, 0.35, None),  # 10
    (3.11, 0.63, 1.53),
    (1.7, 0.21, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.69, None),  # 14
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
