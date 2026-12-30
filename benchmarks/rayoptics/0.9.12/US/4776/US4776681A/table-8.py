"""Projection lens for a television tube, 67.9 mm, F/1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -8.234e-07, 8.469e-10, 1.505e-12, -1.462e-15, 3.394e-19, -2.195e-23),
    2: (0.0, 5.87e-07, 2.435e-09, 4.743e-13, -9.536e-16, 8.105e-19, -3.558e-22),
    5: (-1.0, 3.655e-07, 3.202e-09, -3.679e-13, 8.428e-16, -8.797e-19, 3.881e-22),
    6: (-1.0, 1.848e-06, 4.485e-10, 4.061e-12, -1.669e-15, -7.375e-19, 7.896e-22),
    10: (0.0, -1.233e-06, 5.939e-10, -9.726e-14, 4.616e-18, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (378.348, 6.78, 1.492),  # 1
    (1917.85, 20.844, None),
    (93.352, 20.0, 1.589),
    (-82.485, 20.866, None),
    (-170.505, 7.63, 1.492),  # 5
    (-69.0192, 30.164, None),
    (-38.787, 3.0, 1.492),
    (-42.0, 1.94, 1.439),
    (0.0, 12.7, 1.54),
    (-500.0, 0.0, None),  # 10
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
