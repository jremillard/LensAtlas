"""Projection lens for a television tube, 78.48 mm, F/1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -3.568e-07, -6.422e-10, 2.063e-13, -1.799e-17, -1.073e-19, -5.473e-23),
    2: (0.0, 7.056e-07, -6.771e-11, 1.784e-13, 1.469e-16, -1.012e-19, -3.577e-23),
    3: (-1.0, -4.168e-07, 8.955e-11, 5.212e-14, 5.07e-18, -2.303e-21, 3.823e-24),
    4: (-1.0, -2.98e-07, -8.18e-11, -6.413e-14, 1.105e-17, 1.728e-20, -3.84e-26),
    5: (0.01, -2.465e-06, 1.867e-09, -1.066e-12, 2.506e-15, -3.208e-18, 1.547e-21),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (59.083, 7.0, 1.491),  # 1
    (124.029, 22.605, None),
    (102.219, 27.0, 1.491),
    (-64.593, 42.779, None),
    (-38.637, 2.0, 1.491),  # 5
    (0.0, 6.961489, None),  # 6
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
