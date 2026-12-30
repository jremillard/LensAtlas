"""Projection television lens, 100 mm F/1.6, example 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 816.2779  # of the object

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, 0.0017021, -2.9009e-07, 1.88e-10, -3.6794e-13, 3.8242e-17, 2.9165e-19, -1.0342e-22, -5.6336e-26),
    4: (0.0, 0.0012588, 3.9162e-08, 1.1306e-09, -1.6892e-12, 7.3467e-17, 1.6012e-18, -5.8335e-22, -3.0312e-25),
    5: (0.0, -0.015349, -2.4396e-06, 9.571e-09, -1.4829e-11, 6.4861e-15, 2.8294e-18, -1.4798e-21, 1.7282e-25),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (136.279, 7.0, 1.491),  # 1
    (0.0, 73.0, None),
    (85.212, 11.5, 1.491),
    (-81.147, 39.6, None),
    (0.0, 2.0, 1.491),  # 5
    (0.0, 0.1, None),
    (0.0, 3.5, 1.538),
    (0.0, 19.30701, None),  # 8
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
                coefs=[*terms],  # starts with r^2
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
out["magnification"] = magnification(lens)
print(json.dumps(out))
