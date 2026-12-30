"""Coupling lens and objective for optical discs, example 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 780.0  # nm
STOP = 3
EPD = 0.17  # no value depends on it
DISTANCE = 19.852  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.79279, 0.001566, -2.0097e-05, -7.5199e-06, -2.5449e-06),
    4: (-12.121, 0.0029121, -0.0010973, 0.00017111, -1.221e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-31.1, 1.5, 1.51072),  # 1
    (-13.002, 2.1, None),
    (2.3, 2.75, 1.5031),
    (-4.375, 0.5, None),
    (0.0, 1.25, 1.51072),  # 5
    (0.0, 1.0438, None),  # 6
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
