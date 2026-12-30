"""Projection lens for a television tube, 78.74 mm, F/1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -4.147e-07, -3.654e-10, 3.099e-15, 3.136e-17, 3.928e-21, -1.607e-22),
    2: (0.0, 4.57e-07, -6.796e-12, 1.413e-13, 2.399e-17, -2.066e-19, -4.91e-23),
    3: (-1.0, 3.57e-07, -7.17e-11, 3.577e-13, -3.528e-17, -1.217e-19, 5.967e-23),
    4: (-1.0, 3.82e-07, -3.734e-10, 4.649e-13, 2.219e-17, -2.364e-19, 1.021e-22),
    5: (0.01, -2.344e-06, -8.612e-10, -1.62e-12, 3.729e-15, -3.887e-18, 1.684e-21),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (64.923, 8.0, 1.491),  # 1
    (167.5, 31.649, None),
    (77.213, 19.0, 1.491),
    (-82.19, 41.256, None),
    (-37.991, 2.0, 1.491),  # 5
    (0.0, 7.103514, None),  # 6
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
