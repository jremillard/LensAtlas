"""Projection lens for a television tube, 98 mm, F/1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -8.415e-07, -3.459e-10, -1.754e-14, 9.931e-18, 2.677e-21, 8.838e-26),
    2: (0.0, -6.444e-07, -2.767e-10, -1.466e-14, 2.113e-17, 1.639e-21, -3.375e-25),
    5: (0.0, -6.034e-07, -5.18e-10, -1.675e-13, 1.545e-16, 4.823e-20, -2.839e-23),
    6: (0.0, -1.786e-08, -3.985e-10, -8.618e-14, 7.902e-17, 4.447e-20, -1.152e-23),
    7: (-0.2, -8.718e-07, 5.821e-10, -9.587e-14, -7.466e-17, 8.381e-22, 2.365e-23),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (101.387, 12.64, 1.492),  # 1
    (176.364, 35.27, None),
    (92.755, 23.6, 1.589),
    (-182.539, 30.11, None),
    (669.24, 10.6, 1.492),  # 5
    (1279.583, 33.232, None),
    (-46.976, 6.0, 1.492),
    (-72.0, 5.0, 1.439),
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
