"""Projection lens, 4 elements, 160 mm, f/1.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 1333.95721  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-2.30179, -5.77403e-08, -5.72068e-13, -2.21779e-16, 6.23715e-21),
    5: (-3.93671, -5.36069e-08, -1.88414e-12, 7.85897e-17, -1.29098e-20),
    7: (-0.985658, -2.49975e-07, 2.41518e-11, 1.81392e-16, 3.99397e-23),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (850.0, 7.0, 1.492),  # 1
    (0.0, 134.0, None),
    (173.009, 20.0, 1.51633),
    (-1000.0, 1.0, None),
    (1000.0, 18.0, 1.492),  # 5
    (-239.234, 149.0, None),
    (-78.626, 4.0, 1.492),
    (0.0, 4.03, None),
    (0.0, 10.0, 1.51633),
    (0.0, -0.002826, None),  # 10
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["m"] = abs(magnification(lens))
print(json.dumps(out))
