"""Projection lens for a television tube, 171 mm, F/1.24. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 3155.67  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -1.3531e-07, -2.4488e-12, -1.2515e-14, 9e-19),
    6: (0.0, 2.1085e-08, 5.7437e-12, -1.1273e-14, 1e-18),
    10: (0.0, 4.8046e-07, -7.5855e-12, -1.0961e-14, -7.25e-19),
    11: (0.0, 6.9177e-07, 1.0248e-11, -6.514e-15, -2.6e-19),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (109.3024, 20.0, 1.59142),  # 1
    (183.8506, 8.0, None),
    (166.3703, 8.0, 1.70444),
    (98.9127, 14.0, None),
    (110.1799, 10.0, 1.49416),  # 5
    (141.3717, 66.0, None),
    (122.4549, 41.0, 1.59142),
    (-104.65, 6.0, 1.73432),
    (-187.0275, 25.0, None),
    (900.0, 9.0, 1.49416),  # 10
    (880.0, 58.0, None),
    (-80.551, 7.0, 1.62409),
    (0.0, 21.0, 1.41528),
    (0.0, 7.0, 1.53604),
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
