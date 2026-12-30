"""Projection lens with small lateral color for a small panel, 12 mm, F/5, table 2A. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.6  # nm
STOP = 6
EPD = 0.6  # no value depends on it
DISTANCE = 497.445  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 0.00018743, -1.0081e-06, 1.1545e-09, 1.136e-11, -4.0909e-14, 4.4384e-17),
    2: (-0.1644, 0.00017734, 1.38e-06, -9.4574e-09, -1.9479e-10, -8.2983e-13, 3.1606e-14),
    13: (0.0, 2.2974e-05, -9.6651e-09, 4.4534e-10, -9.3065e-13, -8.7352e-15, 6.8537e-17),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-186.0847, 3.0, 1.49174),  # 1
    (11.2883, 15.69341, None),
    (-271.4427, 1.5, 1.497),
    (9.5378, 4.0, 1.5927),
    (-456.3765, 8.34007, None),  # 5
    (0.0, 10.75956, None),
    (-91.6778, 9.0, 1.43875),
    (-10.0114, 1.8, 1.8061),
    (-23.3591, 0.5, None),
    (61.9879, 8.0, 1.48749),  # 10
    (-19.0062, 0.5, None),
    (-131.7084, 4.0, 1.49174),
    (-36.027, 1.44958, None),
    (0.0, 25.4, 1.71736),
    (0.0, 25.4, 1.5168),  # 15
    (0.0, 1.35, 1.5168),
    (0.0, -0.01237, None),  # 17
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
