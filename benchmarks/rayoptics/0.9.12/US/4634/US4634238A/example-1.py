"""Projection television lens of three plastic lenses, 100 mm F/1.1, example 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.0, -3.167e-08, -1.822e-11, 2.0329e-15, 9.9295e-20),
    3: (-1.0, 1.6086e-07, 4.2009e-11, -2.3208e-14, 7.2981e-18),
    4: (-1.0, 4.0781e-07, -2.7097e-11, -1.3936e-14, 5.9022e-18),
    5: (-1.0, -4.1541e-06, 7.9261e-10, 6.9213e-13, 8.1224e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (155.38, 2.7, 1.492),  # 1
    (185.45, 138.9, None),
    (62.41, 30.9, 1.492),
    (-146.18, 69.4, None),
    (-58.83, 3.0, 1.492),  # 5
    (0.0, 2.155965, None),  # 6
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
