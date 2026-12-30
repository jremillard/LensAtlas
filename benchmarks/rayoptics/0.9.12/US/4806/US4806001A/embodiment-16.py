"""Endoscope objective, 6 elements, 1 mm, f/2.998. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4
    1: (0.0, 0.024015),
    13: (0.0, -0.012297),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (5.9663, 0.3906, 1.883),  # 1
    (0.8272, 1.007, None),
    (0.0, 0.3906, 1.53172),
    (0.0, 0.1875, None),
    (3.0194, 0.5469, 1.72825),  # 5
    (-2.9267, 0.1334, None),
    (0.0, 0.2955, None),
    (5.6257, 0.7125, 1.58913),
    (-0.9698, 0.3125, 1.80518),
    (-1.9298, 0.2068, None),  # 10
    (2.5655, 0.5469, 1.6583),
    (-12.9642, 0.3383, None),
    (-1.2924, 0.2734, 1.80518),
    (-4.2008, 0.3775, None),
    (0.0, 0.7813, 1.54869),  # 15
    (0.0, -0.081998, None),  # 16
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
