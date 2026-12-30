"""Projection lens, 6 elements, 1 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14
    1: (0.0, -0.149766, 0.07413793, -0.9736763, 1.896506, -0.02417086, -3.334207, 3.536537, -1.238885, 0.02692512, 0.01558278, 0.007789865, 0.003567452),
    2: (-1.0, -0.163183, 0.1409167, -0.1624759, -0.5697741, 1.848181, 1.620035, -7.559253, 5.306084, -0.2317715, -0.1296279, -0.06611049, -0.03172791),
    12: (0.0, 0.0, -0.05849441, 0.03485991, -0.06212584, -0.01055966, -0.03393616, -0.003255063, -0.04566054, 0.0, 0.0, 0.0, 0.0),
    13: (0.0, 0.0, 0.04234118, 0.09703144, -0.06590297, -0.001469057, -0.04466862, 0.0004371219, 0.003269438, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.13, 0.15, 1.491),  # 1
    (0.55, 1.52, None),
    (0.0, 0.0, None),
    (1.336, 0.39, 1.72),
    (37.388, 1.35, None),  # 5
    (-0.542, 0.06, 1.8052),
    (-3.108, 0.02, None),
    (-2.468, 0.48, 1.5163),
    (-0.719, 0.01, None),
    (1.386, 0.65, 1.4875),  # 10
    (-5.719, 0.01, None),
    (1.848, 0.21, 1.491),
    (8.249, 0.55, None),
    (0.0, 1.54, 1.5163),
    (0.0, -0.01468492, None),  # 15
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
