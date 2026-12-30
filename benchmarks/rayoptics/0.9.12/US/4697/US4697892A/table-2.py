"""Projection lens for a television tube, 104.3 mm, F/1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (1.326, 1e-07, -1.45e-11, 4.06e-15, -3.35e-19),
    3: (0.01, -1.59e-07, -2e-11, 3.27e-15, -2.58e-18),
    6: (0.01, 2.82e-07, 1.22e-10, -5.38e-14, 1.11e-17),
    7: (0.01, -7.52e-06, 4.8e-09, -1.82e-12, 1.66e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (403.31, 9.1, 1.491),  # 1
    (3045.2, 122.0, None),
    (66.9, 22.32, 1.491),
    (431.31, 10.22, None),
    (132.76, 12.7, 1.491),  # 5
    (-469.26, 60.0, None),
    (-65.01, 2.0, 1.491),
    (0.0, 1.389114, None),  # 8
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
