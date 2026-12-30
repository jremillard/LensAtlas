"""Miniature camera lens, 4 elements, 1.74 mm, f/1.82. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.088  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-9.2194, 0.0059267, 0.1203, -0.096993, 0.72197),
    2: (-7.9314, -0.22017, 1.5093, -4.1724, 7.1253),
    3: (-99.0, -0.13687, -0.33845, 0.0, 0.0),
    4: (-17.4651, -0.64708, -0.030846, 1.979, -6.714),
    6: (-4.304, 0.093049, 0.58262, 0.97251, -1.7735),
    7: (-6.4178, -0.21329, 0.84329, 0.0, 0.0),
    8: (-4.4469, -0.072495, 0.34935, -1.591, 1.3958),
    9: (-2.3809, -0.15055, 0.36264, -1.1311, 0.88684),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.7747, 0.6148, 1.54),  # 1
    (-0.9387, 0.03, None),
    (3.8326, 0.3029, 1.66),
    (1.3702, 0.0839, None),
    (0.0, 0.1578, None),  # 5
    (-0.4651, 0.3, 1.66),
    (-0.9232, 0.03, None),
    (0.6603, 0.4885, 1.54),
    (2.0478, 0.8468, None),
    (0.0, 0.21, 1.52),  # 10
    (0.0, 2.8652, None),  # 11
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
