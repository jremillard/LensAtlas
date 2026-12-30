"""Miniature camera lens, 3 elements, 4.07 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.1889, 0.0080611, -0.018992, 0.1857, -0.58486, 1.0407, -0.93072, 0.34685, 0.0, 0.0),
    2: (8.1297, -0.0022001, 0.019288, -0.13183, 0.38266, -0.62426, 0.51899, -0.1622, 0.0, 0.0),
    3: (-87.1979, -0.32833, -0.0606, -3.6752, 10.216, 163.59, -2061.7, 9972.5, -23013.0, 20915.0),
    4: (-99.0, 0.57321, -2.3752, 7.303, -2.0133, -133.03, 756.92, -2087.9, 2993.3, -1776.4),
    5: (49.999, -0.064829, 0.0074466, 0.55089, -1.856, 3.802, -5.0604, 4.0427, -1.7219, 0.29596),
    6: (-99.0, -0.15443, 0.044545, -0.14403, 0.54358, -1.2133, 1.6117, -1.2748, 0.5463, -0.096715),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.0797, 0.6526, 1.53),  # 1
    (3.3396, 0.8187, None),
    (-4.9229, 0.24, 1.53),
    (5.5747, 0.6385, None),
    (-8.8702, 0.3307, 1.53),  # 5
    (16.5497, 0.4095, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.4051, None),  # 8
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
