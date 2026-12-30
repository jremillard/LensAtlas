"""Zoom lens, 6 elements, 30.8 to 117 mm, f/3.6 to 10.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8, d12
    1: (2.241, 15.21, 5.616762),
    2: (24.697, 5.718, 35.349872),
    3: (30.171, 3.33, 56.981446),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    5: (0.0, 0.0, -0.00015943, 0.0, -4.8147e-06, 0.0, -1.1688e-09, 0.0, 2.3419e-10, 0.0, -2.296e-11, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, 0.0, -9.7377e-05, 0.0, -7.5056e-06, 0.0, 9.6763e-08, 0.0, -1.5924e-09, 0.0, -1.843e-11, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, -0.00064739, 0.00043159, -0.00010893, 1.3437e-05, 2.9826e-07, -2.1444e-07, -2.3491e-09, 2.6706e-09, 7.3038e-11, -2.6216e-11, 9.1222e-15, 1.2488e-14, 2.4048e-15, 1.7586e-15),
    10: (0.0, -0.00071805, 0.00027369, -4.0566e-05, -1.7442e-06, 1.2331e-07, 2.2604e-07, -3.6455e-08, 1.7169e-10, 2.6468e-10, -1.3134e-11, -2.3717e-14, 1.2153e-14, 0.0, 3.4663e-16),
}  # fmt: skip


def rows(d4, d8, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (-21.347, 3.3, 1.834),  # 1
        (-34.775, 0.1, None),
        (122.277, 4.8, 1.48749),
        (-28.54, d4, None),
        (14.242, 1.75, 1.84666),  # 5
        (12.378, 1.95, None),
        (-70.993, 6.25, 1.48749),
        (-11.078, d8, None),
        (-42.0, 3.85, 1.5834),
        (-16.528, 1.65, None),  # 10
        (-11.35, 0.8, 1.8042),
        (273.334, d12, None),  # 12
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
                coefs=[0.0, 0.0, *terms],  # starts with r^1
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
