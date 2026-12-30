"""Projection lens for a television tube, wide angle, F/1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 701.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-6.3741, -1.769e-06, -3.445e-09, 2.5723e-12, -5.3853e-16),
    2: (0.2738, -1.8085e-06, -2.5767e-09, 2.6339e-12, -5.7156e-16),
    5: (-138.085, 1.8057e-06, -7.4569e-10, -5.7472e-13, 7.5759e-17),
    6: (-1.8908, 4.8071e-08, 1.2516e-09, -1.459e-12, 1.5522e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (92.9391, 7.0487, 1.4936),  # 1
    (123.69, 16.5904, None),
    (86.3, 17.3, 1.62286),
    (-101.822, 29.6586, None),
    (181.3277, 8.012, 1.4936),  # 5
    (-152.796, 17.6, None),
    (-40.234, 3.0, 1.5401),
    (0.0, 4.2, 1.41),
    (0.0, 13.8, 1.5401),  # 9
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = abs(magnification(lens))
out["focus"] = None  # this program cannot calculate it
print(json.dumps(out))
