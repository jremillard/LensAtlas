"""Objective for optical discs, old form for comparison. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 780.0  # nm
STOP = 1
EPD = 0.2  # no value depends on it
DISTANCE = 23.1  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.86603, 0.00054749, -8.4538e-05, 3.9328e-06, -6.9265e-07),
    2: (-10.268, -0.0005856, 7.5018e-05, -1.5281e-05, 7.5722e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.755, 3.25, 1.5031),  # 1
    (-4.558, 0.11, None),
    (0.0, 1.25, 1.51072),
    (0.0, 2.2908, None),  # 4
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
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
