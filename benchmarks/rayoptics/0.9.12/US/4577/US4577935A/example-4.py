"""Projection television lens, 100 mm F/1.05, example 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 971.5341  # of the object

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, 0.0033122, -1.448e-07, 7.6214e-11, -5.7497e-14, 4.6838e-18, 4.8343e-21, -8.0975e-25, -1.3712e-28),
    5: (0.0, 0.00017879, 3.9716e-08, 4.6853e-11, -1.94e-14, 9.8969e-19, 9.046e-21, 5.0557e-25, 2.6655e-29),
    6: (0.0, -0.012599, -3.5625e-06, 1.0372e-08, -1.3023e-11, 6.4752e-15, 2.4089e-19, -1.1402e-21, 2.2772e-25),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (168.929, 17.6, 1.491),  # 1
    (0.0, 59.2, None),
    (138.735, 17.9, 1.62),
    (-214.948, 2.0, 1.491),
    (-132.472, 38.7, None),  # 5
    (0.0, 10.8, 1.491),
    (0.0, 9.591834, None),  # 7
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
                coefs=[*terms],  # starts with r^2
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
