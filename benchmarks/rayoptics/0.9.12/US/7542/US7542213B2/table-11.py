"""Zoom projection lens, 11 elements, 1 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-0.4131, -0.13992, 0.0095225, 0.013179, -0.0044864),
    13: (-0.0395, -0.022704, 0.0033623, -7.5512e-05, -0.0011795),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.52, 0.0557, 1.70336),  # 1
    (0.9535, 0.2888, None),
    (-5.8498, 0.0395, 1.67005),
    (2.3556, 0.4881, None),
    (314.1502, 0.1344, 1.77691),  # 5
    (-3.3862, 0.0093, None),
    (1.9315, 0.3131, 1.835),
    (-1.5514, 0.0395, 1.835),
    (-4.7592, 0.6985, None),
    (1.4598, 0.1511, 1.49482),  # 10
    (-1.9515, 0.0127, None),
    (3.8888, 0.0697, 1.835),
    (0.8715, 0.2215, None),
    (-0.5144, 0.0395, 1.83499),
    (5.2763, 0.3202, 1.52536),  # 15
    (-0.7157, 0.0093, None),
    (-24.0001, 0.2953, 1.58653),
    (-1.0818, 0.0139, None),
    (3.2535, 0.2384, 1.835),
    (-4.2, 0.4645, None),  # 20
    (0.0, 1.3007, 1.51633),
    (0.0, -0.003354, None),  # 22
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
