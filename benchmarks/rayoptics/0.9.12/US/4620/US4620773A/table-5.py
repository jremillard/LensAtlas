"""Projection television lens, F/0.9, glass lens in the middle. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 1230.361  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-13.67, -1.208e-08, -1.366e-11, 2.585e-15, -1.869e-19),
    5: (0.0, 3.297e-07, 5.366e-11, 3.668e-15, 1.278e-17),
    6: (0.0, 1.084e-06, -5.694e-10, 3.706e-13, -6.661e-17),
    7: (-0.3, -3.666e-06, 7.146e-10, 2.208e-13, -1.362e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (364.876, 10.0, 1.4936),  # 1
    (-734.887, 120.0, None),
    (92.869, 32.0, 1.5403),
    (697.941, 12.16, None),
    (95.724, 20.0, 1.4936),  # 5
    (635.924, 50.019, None),
    (-74.495, 3.0, 1.4936),
    (0.0, 11.53917, None),  # 8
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
