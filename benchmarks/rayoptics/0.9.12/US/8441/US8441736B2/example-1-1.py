"""Projection lens, 5 elements, 1 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14
    1: (0.0, -0.20611, -0.032988, -0.92965, 2.052, -0.05823, -3.4154, 3.555, -1.2508, 0.031021, 0.018385, 0.0092787, 0.0042787),
    2: (-1.0, -0.21362, -0.090597, -0.024703, -0.60849, 2.0005, 1.8197, -7.6066, 5.2825, -0.32058, -0.1899, -0.10001, -0.048906),
    9: (0.0, 0.0, -0.068274, -0.034926, 0.066632, -0.03463, -0.035487, 0.0033322, 0.018266, 0.0, 0.0, 0.0, 0.0),
    10: (0.0, 0.0, 0.04519, 0.062052, -0.097362, 0.0077395, 0.034726, 0.00052465, -0.014037, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.792, 0.15, 1.491),  # 1
    (0.583, 1.96, None),
    (2.109, 0.27, 1.7859),
    (-9.876, 1.6, None),
    (-0.916, 0.06, 1.8052),  # 5
    (3.642, 0.02, None),
    (5.233, 0.41, 1.713),
    (-1.196, 0.1, None),
    (1.708, 0.65, 1.491),
    (-1.491, 0.46, None),  # 10
    (0.0, 1.54, 1.5163),
    (0.0, -0.007066786, None),  # 12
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
