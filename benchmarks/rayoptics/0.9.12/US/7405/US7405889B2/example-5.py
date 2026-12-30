"""Zoom lens, 5 elements, 5.904 to 11.498 mm, f/3.58 to 5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.3  # no value depends on it

POSITIONS = {  # d4, d9, d11
    1: (6.46, 7.51, 1.2),
    2: (3.68, 9.43, 1.19),
    3: (1.3, 12.66, 1.16),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.497, -0.000519094, -8.99866e-05, 3.08269e-06, -4.03659e-10),
    6: (-1.345, 0.00168161, 7.65859e-05, -9.37869e-06, 8.94817e-07),
    9: (0.0, 0.00357902, 0.000392389, 2.36601e-06, 2.89859e-08),
}  # fmt: skip


def rows(d4, d9, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (114.165, 1.0, 1.8061),  # 1
        (3.318, 1.4, None),
        (6.53, 1.7, 1.84666),
        (20.319, d4, None),
        (0.0, -0.2, None),  # 5
        (4.04, 2.3, 1.58313),
        (-927.117, 0.8, 1.84666),
        (7.532, 2.4, 1.48749),
        (-11.782, d9, None),
        (0.0, 1.3, 1.51633),  # 10
        (0.0, d11, None),  # 11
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
