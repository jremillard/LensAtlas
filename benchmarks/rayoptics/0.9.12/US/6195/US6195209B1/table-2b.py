"""Projection lens with small lateral color for a small panel, 12 mm, F/5, table 2B. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.6  # nm
STOP = 6
EPD = 0.6  # no value depends on it
DISTANCE = 495.807  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 0.00017194, -7.5475e-07, 2.1301e-10, 1.0133e-11, -2.75e-14, 2.1094e-17),
    2: (-0.1644, 0.00016679, 1.6614e-06, -1.7644e-08, -6.5292e-11, 4.4482e-13, 7.6509e-15),
    13: (0.0, 2.0353e-05, -6.342e-09, 4.002e-10, -1.3029e-12, -4.9655e-15, 5.6123e-17),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-373.3806, 3.0, 1.49174),  # 1
    (13.4329, 13.61509, None),
    (-197.8296, 1.5, 1.713),
    (13.0362, 4.0, 1.80518),
    (147.1213, 10.49557, None),  # 5
    (0.0, 11.11013, None),
    (330.3008, 9.0, 1.497),
    (-9.6915, 1.8, 1.8061),
    (-24.8691, 0.5, None),
    (307.3694, 8.0, 1.51742),  # 10
    (-17.8236, 0.5, None),
    (-91.4836, 4.0, 1.49174),
    (-36.8932, 2.52287, None),
    (0.0, 25.4, 1.71736),
    (0.0, 25.4, 1.5168),  # 15
    (0.0, 1.35, 1.5168),
    (0.0, -0.00123, None),  # 17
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
