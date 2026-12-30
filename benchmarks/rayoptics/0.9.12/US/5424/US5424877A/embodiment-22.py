"""Endoscope objective, 6 elements, 1 mm, f/6.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 0.23739, -0.099493, 0.0),
    11: (-1.2823, 0.0040717, -0.0011266, -0.00037668),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-20.9325, 0.2617, 1.7682),  # 1
    (2.0703, 0.4082, None),
    (3.1899, 0.2093, 1.78472),
    (0.6724, 0.3253, None),
    (0.0, 1.5805, 1.7725),  # 5
    (0.0, 3.5444, 1.7725),
    (-2.5782, 1.4285, None),
    (4.5018, 1.3464, 1.51633),
    (-2.3994, 0.9222, 1.80518),
    (0.0, 1.288, 1.56384),  # 10
    (-3.8254, 4.36042, None),  # 11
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
