"""Lens that images the field frame onto the mask of a wafer scanner, 3.74x, 193 nm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 193.3  # nm
STOP = 9
EPD = 1.0  # no value depends on it
DISTANCE = 32.95  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (2.4978, -4.3481e-08, -7.8594e-14, -2.0935e-17, 8.6082e-23),
    10: (-0.284, -4.1616e-08, -1.1523e-12, -4.8136e-18, -5.8384e-21),
    12: (-0.6222, -3.5043e-08, 1.0875e-12, 2.1557e-16, -3.6907e-21),
    19: (-0.9715, -5.9896e-08, -2.8284e-12, 1.2407e-16, 2.9936e-21),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-38.69, 37.88, 1.5014),  # 1
    (-73.41, 0.9, None),
    (2696.07, 33.32, 1.5014),
    (-191.13, 0.9, None),
    (329.78, 41.98, 1.5603),  # 5
    (-514.77, 28.53, None),
    (334.07, 34.03, 1.5603),
    (-570.33, 161.49, None),
    (0.0, 6.0, None),
    (130.2, 30.35, 1.5603),  # 10
    (324.12, 99.95, None),
    (211.39, 11.4, 1.5603),
    (127.1, 230.32, None),
    (0.0, 216.9, None),
    (-851.36, 37.33, 1.5603),  # 15
    (-237.99, 0.9, None),
    (133.05, 46.59, 1.5603),
    (275.7, 42.03, None),
    (240.69, 12.0, 1.5603),
    (101.8, 91.62, None),  # 20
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
out["image"] = focus(lens)
print(json.dumps(out))
