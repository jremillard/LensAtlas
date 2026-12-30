"""Projection lens for a television tube, 78.27 mm, F/1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -5.394e-07, -7.509e-10, 2.98e-13, 2.197e-17, -9.188e-20, -5.645e-23),
    2: (0.0, 5.062e-07, -1.028e-10, 2.579e-13, 2.388e-16, -6.914e-20, -4.258e-23),
    3: (-1.0, -4.653e-07, 7.778e-11, 5.899e-14, 3.768e-18, -2.063e-21, 1.237e-24),
    4: (-1.0, -3.364e-07, -1.158e-10, -5.415e-14, 9.965e-18, 1.264e-20, -6.475e-26),
    5: (0.01, 1.58e-06, -1.122e-09, -8.019e-13, 5.435e-16, 5.326e-19, -4.744e-22),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (59.859, 8.0, 1.491),  # 1
    (126.597, 20.019, None),
    (104.999, 29.0, 1.491),
    (-62.298, 40.731, None),
    (-38.32, 5.0, 1.586),  # 5
    (-44.605, 3.0, None),
    (-42.0, 6.0, 1.526),
    (-48.0, 7.0, 1.46),
    (0.0, 0.0, None),  # 9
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
