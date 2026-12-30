"""Projection lens for a television tube, 143.8 mm, F/1.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 1722.9  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -9.227e-08, -1.847e-12, -1.525e-15, 8.643e-20),
    10: (0.0, 5.352e-07, -3.344e-10, 2.95e-13, -6.651e-17),
    11: (-1.0, 1.401e-07, -3.942e-10, 1.706e-13, -9.423e-18),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (120.7, 16.25, 1.49311),  # 1
    (2215.984, 0.96, None),
    (144.213, 20.08, 1.62287),
    (-400.0, 5.74, 1.6241),
    (108.3, 70.6, None),  # 5
    (125.539, 20.1, 1.62287),
    (-93.688, 5.7, 1.6241),
    (-237.072, 17.2, None),
    (168.004, 8.1, 1.49311),
    (114.702, 40.2, None),  # 10
    (-70.222, 6.7, 1.49311),
    (0.0, 0.0, None),
    (0.0, 10.8, 1.41),
    (0.0, 9.7, 1.51872),
    (0.0, 0.0, None),  # 15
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
