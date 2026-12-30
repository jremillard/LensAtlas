"""Coupling lens and objective for optical discs, example 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 780.0  # nm
STOP = 3
EPD = 0.27  # no value depends on it
DISTANCE = 10.0045  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.77556, 0.0010037, -0.00011849, 5.6963e-07, -3.5681e-06),
    4: (-11.942, 0.00047219, -0.00025421, -4.8989e-07, 2.261e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-59.952, 1.5, 1.51072),  # 1
    (-11.119, 12.9, None),
    (2.285, 2.75, 1.5031),
    (-4.063, 0.5, None),
    (0.0, 1.25, 1.51072),  # 5
    (0.0, 1.0948, None),  # 6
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
out["magnification"] = magnification(lens)
print(json.dumps(out))
