"""Projection lens with small lateral color for a small panel, 13.4 mm, F/3, table 1B. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.6  # nm
STOP = 6
EPD = 0.67  # no value depends on it
DISTANCE = 990.865  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 7.6176e-07, 1.0942e-08, -7.078e-11, 5.5932e-14, 1.0626e-16, -5.0397e-20),
    2: (-0.87623, 2.2483e-05, -2.991e-08, 1.5696e-09, -7.5487e-12, -1.3617e-14, 1.0615e-16),
    13: (0.0, 1.5668e-05, 2.0198e-08, -1.4769e-10, 6.7756e-13, -1.4567e-15, 1.7726e-18),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (103.609, 3.32, 1.49174),  # 1
    (11.1107, 18.27333, None),
    (-46.8988, 1.66, 1.497),
    (72.0284, 5.395, 1.7495),
    (-39.0089, 16.24558, None),  # 5
    (0.0, 16.96362, None),
    (0.0, 7.885, 1.48749),
    (-17.2589, 1.66, 1.80518),
    (-46.1508, 0.415, None),
    (67.5491, 8.3, 1.58913),  # 10
    (-32.1168, 0.415, None),
    (-332.0, 4.98, 1.49174),
    (-43.6995, 5.00249, None),
    (0.0, 30.0, 1.5168),
    (0.0, 2.75, 1.45846),  # 15
    (0.0, 4.36043, None),  # 16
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
