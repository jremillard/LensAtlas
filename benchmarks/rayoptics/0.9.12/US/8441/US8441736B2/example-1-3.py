"""Projection lens, 5 elements, 1 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14
    1: (0.0, -0.19194, 0.060434, -1.003, 1.9532, -0.019676, -3.3435, 3.5254, -1.239, 0.024894, 0.014104, 0.0069466, 0.0031683),
    2: (-1.0, -0.1797, 0.024397, -0.091191, -0.64031, 1.9674, 1.7963, -7.5185, 5.2246, -0.30912, -0.18222, -0.095546, -0.046555),
    8: (0.0, 0.0, -0.038362, -0.016484, 0.047312, 0.046392, 0.015065, -0.016922, -0.030579, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, 0.0, 0.059667, 0.075026, -0.041998, 0.0013128, 0.065687, 0.07574, 0.054662, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.825, 0.15, 1.491),  # 1
    (0.555, 1.36, None),
    (0.0, 0.58, None),
    (3.403, 0.28, 1.7995),
    (-3.679, 1.46, None),  # 5
    (-1.513, 0.06, 1.8052),
    (2.492, 0.03, None),
    (3.146, 0.42, 1.6779),
    (-1.415, 0.01, None),
    (4.844, 0.76, 1.4875),  # 10
    (-1.292, 0.59, None),
    (0.0, 1.54, 1.5163),
    (0.0, -0.01256913, None),  # 13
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
