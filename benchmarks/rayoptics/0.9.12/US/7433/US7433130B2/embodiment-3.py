"""Projection lens, 11 elements, 16.69 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.83  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-0.8653, 1.966e-06, -1.133e-07, 1.078e-09, -5.355e-12, 9.792e-15),
    4: (-4.329, 3.949e-06, -1.434e-07, 1.056e-09, -4.834e-12, 8.662e-15),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (31.63, 1.6, 1.744),  # 1
    (17.33, 10.03, None),
    (-50.59, 2.5, 1.58313),
    (25.79, 11.13, None),
    (705.99, 5.74, 1.62588),  # 5
    (-40.55, 47.93, None),
    (47.45, 3.84, 1.53172),
    (-1151.27, 19.27, None),
    (29.49, 2.71, 1.51823),
    (72.63, 2.25, None),  # 10
    (0.0, 12.69, None),
    (-332.96, 1.0, 1.834),
    (17.25, 5.4, 1.48749),
    (-27.08, 2.43, None),
    (-17.91, 1.1, 1.834),  # 15
    (42.3, 4.88, 1.48749),
    (-32.19, 0.6, None),
    (103.58, 7.59, 1.48749),
    (-22.02, 0.6, None),
    (91.73, 2.72, 1.80518),  # 20
    (-178.03, 2.0, None),
    (0.0, 27.24, 1.51633),
    (0.0, 18.0, 1.80518),
    (0.0, 12.87913, None),  # 24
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
