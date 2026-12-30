"""Zoom projection lens, 12 elements, 1 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    5: (-0.0039, 0.010954, 0.054319, -0.025318, -0.047108, 0.046723, 7.7821e-05),
    6: (-0.5801, -0.040237, 0.061438, -0.013953, -0.14472, 0.1856, -0.061613),
    15: (0.0, -0.40459, 0.53221, -1.1063, 1.7673, 0.0, 0.0),
    16: (0.0, -0.30799, 0.43593, -0.67514, 0.51328, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.9636, 0.1815, 1.62041),  # 1
    (1.1373, 0.4958, None),
    (-4.9395, 0.0934, 1.51633),
    (3.768, 0.0104, None),
    (2.2411, 0.1556, 1.51007),  # 5
    (1.5649, 1.2126, None),
    (3.9259, 0.2455, 1.834),
    (-8.9035, 0.5965, None),
    (0.0, 0.1757, None),
    (2.2397, 0.3642, 1.79952),  # 10
    (-2.1408, 0.0783, 1.7552),
    (5.1786, 0.9443, None),
    (1.9797, 0.1753, 1.72342),
    (-12.693, 0.0515, None),
    (5.8648, 0.0778, 1.68893),  # 15
    (1.086, 0.2291, None),
    (-0.899, 0.0714, 1.8061),
    (3.0722, 0.3494, 1.51633),
    (-1.1474, 0.0276, None),
    (13.9812, 0.3438, 1.62041),  # 20
    (-1.4624, 0.0259, None),
    (4.2703, 0.2753, 1.62041),
    (-3.5913, 0.3805, None),
    (0.0, 1.543, 1.51633),
    (0.0, -0.00012, None),  # 25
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
