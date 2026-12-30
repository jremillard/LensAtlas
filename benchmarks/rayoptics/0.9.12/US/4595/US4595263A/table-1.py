"""Projection television lens of three lenses for a curved tube, 137 mm F/1.0. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 525.0  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 1160.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 8.87e-08, -1.131e-11, 2.566e-16, 0.0),
    4: (0.0, 2.88e-07, 4.906e-11, -4.938e-15, 3.06e-18),
    5: (0.0, -8.359e-08, 1.48e-11, -1.753e-15, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (95.89, 33.0, 1.49),  # 1
    (2390.0, 34.15, None),
    (0.0, 8.5, 1.49),
    (-939.82, 46.32, None),
    (200.31, 29.96, 1.49),  # 5
    (-129.73, 47.75, None),
    (-133.33, 15.0, 1.52),  # 7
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
