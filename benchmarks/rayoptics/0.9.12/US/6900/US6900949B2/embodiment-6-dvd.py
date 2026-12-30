"""Collimator and objective for DVD and CD, DVD, NA 0.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.16  # no value depends on it
DISTANCE = 13.5  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, 0.002396, 0.0002571, 1.913e-05, 5.241e-06, 0.0),
    5: (-0.5, -0.000649, 0.0009602, -0.0008344, 0.0005934, -0.0002938),
    6: (0.0, 0.03487, -0.00565, -0.004959, 0.0025, -0.000372),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-3.42, 1.2, 1.54082),  # 1
    (-2.75, 1.0, None),
    (0.0, 4.0, 1.51452),
    (0.0, 5.0, None),
    (1.464, 1.4, 1.54082),  # 5
    (-6.0, 1.17, None),
    (0.0, 0.6, 1.5803),
    (0.0, -0.0022244, None),  # 8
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
