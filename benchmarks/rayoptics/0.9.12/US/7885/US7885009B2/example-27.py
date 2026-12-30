"""Projection lens, 8 elements, 7.6 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.38  # no value depends on it

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    3: (-1.0, 0.0025451, -0.00033929, 0.00069551, -0.00034108, -3.2434e-06, 2.391e-05, 5.2169e-06, -6.24e-07, -6.659e-07, -1.5133e-07, 2.9112e-08, 2.6857e-08, -4.7952e-09),
    4: (-1.0, -0.00046157, 0.0046502, -0.0027729, 0.00023846, 0.00020792, 2.0683e-05, -1.5622e-05, -6.6064e-06, -4.7277e-08, 6.0675e-07, 9.9958e-08, -2.6839e-08, -1.8832e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (13.154, 0.8, 1.74),  # 1
    (4.067, 1.53, None),
    (7.638, 2.0, 1.491),
    (7.463, 1.52, None),
    (43.555, 6.18, 1.7847),  # 5
    (-9.167, 1.15, None),
    (0.0, 3.9, None),
    (-18.505, 0.8, 1.8061),
    (13.655, 2.0, None),
    (38.857, 3.0, 1.7292),  # 10
    (-9.29, 1.35, None),
    (27.472, 0.8, 1.8467),
    (9.06, 3.0, 1.497),
    (-37.297, 0.1, None),
    (12.834, 2.0, 1.4875),  # 15
    (66.582, 3.4, None),
    (0.0, 11.5, 1.9037),
    (0.0, 2.1, 1.5163),
    (0.0, -0.00293992, None),  # 19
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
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
