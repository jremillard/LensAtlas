"""Projection lens with small lateral color for a small panel, 13.4 mm, F/3, table 1H. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.6  # nm
STOP = 6
EPD = 0.67  # no value depends on it
DISTANCE = 989.871  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -3.593e-07, 8.2239e-09, -7.0588e-11, 7.1058e-14, 1.3597e-16, -1.5686e-19),
    2: (-0.87623, 2.4857e-05, -4.0707e-08, 1.484e-09, -7.8653e-12, -1.4656e-14, 1.2211e-16),
    13: (0.0, 1.4517e-05, 2.2248e-08, -1.3968e-10, 6.5242e-13, -1.6562e-15, 2.2768e-18),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (88.3121, 3.32, 1.49174),  # 1
    (10.934, 17.7133, None),
    (-90.1977, 1.66, 1.713),
    (55.5315, 5.395, 1.69894),
    (-36.9749, 16.0215, None),  # 5
    (0.0, 16.75151, None),
    (0.0, 7.885, 1.48749),
    (-17.4485, 1.66, 1.80518),
    (-45.6537, 0.415, None),
    (73.8137, 8.3, 1.58913),  # 10
    (-31.7233, 0.415, None),
    (-332.0, 4.98, 1.49174),
    (-43.6995, 5.554, None),
    (0.0, 30.0, 1.5168),
    (0.0, 2.75, 1.45846),  # 15
    (0.0, 5.01303, None),  # 16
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
