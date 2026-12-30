"""Scanner reading lens, 6 elements, 43 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.023233, -9.87032e-07, 9.11501e-10, -1.25253e-11, -2.63762e-14),
    6: (0.002083, -8.2553e-06, 1.02286e-07, -3.94557e-09, 2.92095e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (19.45, 6.335, 1.816),  # 1
    (146.457, 1.988, 1.79202),
    (39.169, 0.1, None),
    (15.318, 2.87, 1.847),
    (10.551, 10.226, None),  # 5
    (-10.031, 2.205, 1.847),
    (-13.476, 0.1, None),
    (-84.284, 1.535, 1.81654),
    (97.325, 4.938, 1.8331),
    (-20.408, 28.704, None),  # 10
    (0.0, 0.7, 1.51633),
    (0.0, 1.089243, None),  # 12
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
