"""Projection lens for a pocket projector, 7.91 mm, f/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.4  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-45.7, -0.000225, 6.28e-06, -9.02e-08, 4.14e-10, 1.59e-12),
    2: (-0.804, -0.00121, 3.63e-05, -7.75e-07, 3.47e-09, 5.68e-11),
    10: (0.0, -3.46e-05, -4.64e-06, 8.82e-08, 7.61e-11, -4.24e-11),
    11: (0.0, 0.000286, -6.3e-06, 1.17e-07, -7.37e-10, -3.18e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (18.06, 1.5, 1.525),  # 1
    (3.78, 6.15, None),
    (11.52, 3.23, 1.806),
    (-33.37, 2.73, None),
    (0.0, 2.86, None),  # 5
    (-10.37, 0.8, 1.548),
    (11.44, 4.39, 1.618),
    (-5.12, 0.8, 1.847),
    (-9.49, 3.44, None),
    (10.86, 3.05, 1.525),  # 10
    (-35.73, 8.323, None),  # 11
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
out["TT"] = None  # this program cannot calculate it
print(json.dumps(out))
