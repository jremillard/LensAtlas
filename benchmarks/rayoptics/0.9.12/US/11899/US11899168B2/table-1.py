"""Miniature camera lens, 3 elements, 4.21 mm, f/2.57. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-1.467, 0.00735, -0.0915, 0.168, -1.12, 2.55, -3.2, 1.08, 1.61, -1.21),
    2: (16.7807, -0.436, 0.778, -13.9, 79.9, -242.0, 440.0, -492.0, 313.0, -87.6),
    3: (72.6815, -0.165, 1.03, -13.4, 76.0, -221.0, 374.0, -376.0, 208.0, -49.1),
    4: (27.7518, 0.169, 0.569, -3.86, 20.9, -54.3, 61.3, 7.37, -75.8, 47.3),
    5: (52.6033, -1.55, 10.1, -63.4, 245.0, -594.0, 909.0, -852.0, 445.0, -99.6),
    6: (-91.952, 0.444, -3.37, 9.14, -15.1, 16.1, -10.9, 4.56, -1.07, 0.106),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.4145, 0.6163, 1.55),  # 1
    (3.7232, 0.0661, None),
    (7.4779, 0.23, 1.65),
    (14.0183, 1.7955, None),
    (8.1546, 0.2817, 1.54),  # 5
    (1.3354, 0.3403, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.3651, None),  # 8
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
