"""Projection lens for a television tube, F/0.91, 42 degrees. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -2.6698e-07, 1.50245e-11, -1.28204e-14, -6.59436e-20),
    2: (0.0, 4.79662e-08, 1.64343e-11, -9.48377e-15, 1.65452e-18),
    5: (0.0, -2.39095e-06, 2.7099e-09, -7.72658e-13, 2.16729e-16),
    6: (0.0, -1.16709e-06, 6.06623e-10, -1.79295e-13, 4.14666e-17),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (81.78, 26.44, 1.493),  # 1
    (-2018.23, 70.8, None),
    (92.07, 21.15, 1.591),
    (-172.79, 29.1, None),
    (-48.6, 5.29, 1.493),  # 5
    (236.13, 12.95, None),
    (0.0, 8.26, 1.507),  # 7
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
