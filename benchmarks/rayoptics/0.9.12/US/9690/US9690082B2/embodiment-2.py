"""Projection lens, 10 elements, 9.166 mm, f/1.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.46  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (5.01187, -3.01e-07, -1.98e-09, 9.26e-12, -1.69e-14),
    2: (-0.70861, -1.09e-05, -1.07e-08, 2.61e-10, 3.31e-13),
    18: (0.0, -3.73e-05, 1.84e-08, 9.67e-10, 1.53e-12),
    19: (-1.00729, 6.19e-06, 9.24e-08, -4.64e-10, -5.21e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (47.55154, 3.88, 1.525),  # 1
    (12.59388, 13.377, None),
    (-27.02, 1.5, 1.8061),
    (27.02, 9.02, None),
    (1000.0, 8.0, 1.8061),  # 5
    (-35.3563, 0.1, None),
    (29.89426, 5.73, 1.788),
    (1000.0, 15.769, None),
    (0.0, 6.708, None),
    (-85.2672, 3.02, 1.497),  # 10
    (-11.5916, 0.6, 1.72825),
    (33.58355, 0.1, None),
    (20.18161, 0.8, 1.834),
    (13.94329, 4.51, 1.497),
    (-63.4386, 1.05, None),  # 15
    (96.72, 2.05, 1.84666),
    (-93.72, 0.126, None),
    (30.9841, 6.96, 1.51633),
    (-20.4768, 4.87, None),
    (0.0, 14.0, 1.51633),  # 20
    (0.0, 0.65, 1.48749),
    (0.0, 2.98, None),  # 22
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
