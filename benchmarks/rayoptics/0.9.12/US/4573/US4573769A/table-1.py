"""Projection television lens of two lenses for a curved tube, 140 mm F/0.94. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 525.0  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 1300.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.0, 7.023e-08, -1.33e-13, 7.157e-18, 2.866e-21),
    4: (-1.0, 1.526e-07, -1.411e-12, -1.822e-15, 1.406e-19),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (126.03, 25.0, 1.5756),  # 1
    (709.2, 97.63, None),
    (100.05, 32.27, 1.5756),
    (-772.7, 63.43, None),
    (-150.15, 12.0, 1.52),  # 5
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
out["f_picture"] = None  # this program cannot calculate it
print(json.dumps(out))
