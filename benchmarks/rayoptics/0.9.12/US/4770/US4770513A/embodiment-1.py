"""Projection lens for a television tube, 106.5 mm, F/1.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 1003.6  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -2.232e-07, -8.053e-11, 2.548e-14, -6.589e-18),
    6: (0.0, 6.576e-07, -1.742e-10, 7.448e-14, 3.381e-18),
    7: (-1.0, -1.91e-07, -8.626e-10, 2.777e-13, -6.437e-17),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (108.818, 13.0, 1.49397),  # 1
    (707.141, 58.0, None),
    (116.671, 20.0, 1.62041),
    (-166.3, 23.0, None),
    (231.147, 6.5, 1.49397),  # 5
    (164.907, 30.37, None),
    (-47.143, 5.0, 1.49397),
    (0.0, 0.0, None),
    (0.0, 16.0, 1.41),
    (0.0, 7.0, 1.51953),  # 10
    (0.0, 0.0, None),  # 11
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
out["magnification"] = magnification(lens)
print(json.dumps(out))
