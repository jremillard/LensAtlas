"""Projection lens for a television tube, 133.2 mm, F/1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.01, -7.48e-08, -4.12e-12, -5.56e-16, 2.91e-20),
    4: (0.01, -9.3e-08, 1.94e-11, -1.57e-15, 1.08e-19),
    8: (0.01, 7.22e-07, -2.45e-10, 1.76e-13, -5.59e-17),
    9: (0.01, 9.77e-07, -4.23e-10, 1.82e-13, 3e-17),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (175.713, 13.0, 1.491),  # 1
    (464.585, 79.614, None),
    (85.923, 28.95, 1.491),
    (-4411.9, 39.721, None),
    (78.041, 9.788, 1.5161),  # 5
    (159.04, 6.408, None),
    (0.0, 5.0, 1.491),
    (1352.187, 27.319, None),
    (-50.861, 3.0, 1.491),
    (0.0, 8.526075, None),  # 10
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
