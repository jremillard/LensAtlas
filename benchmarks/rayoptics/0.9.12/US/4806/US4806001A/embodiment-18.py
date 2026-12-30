"""Endoscope objective, 6 elements, 1 mm, f/3.01. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4
    1: (-1.0, 0.01286),
    12: (0.0, 0.029866),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (7.0922, 0.3901, 1.883),  # 1
    (0.932, 1.8376, None),
    (1.9116, 0.9886, 1.713),
    (-3.8101, 0.0043, None),
    (0.0, 0.08, None),  # 5
    (2.9288, 0.7605, 1.51633),
    (-0.7899, 0.3121, 1.80518),
    (-1.3346, 0.3051, None),
    (-1.0142, 0.234, 1.72825),
    (-2.2485, 0.0564, None),  # 10
    (6.3079, 0.5462, 1.51633),
    (-6.205, 0.7803, None),
    (0.0, 0.3901, 1.51633),
    (0.0, -0.093522, None),  # 14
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
