"""Zoom lens, 6 elements, 28.95 to 78 mm, f/3.62 to 9.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d13
    1: (11.12, 7.808078),
    2: (3.56, 36.753714),
    3: (1.45, 58.551667),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.394, 0.0001876, 1.895e-06, -6.44e-09, 6.828e-10),
    10: (66.95, 8.199e-05, 1.02e-06, -1.057e-08, 1.944e-10),
    11: (0.0, 6.831e-06, 6.229e-07, -1.408e-08, 1.871e-10),
}  # fmt: skip


def rows(d9, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (-23.54, 1.5, 1.72874),  # 1
        (145.49, 0.28, None),
        (65.99, 5.48, 1.51633),
        (-13.37, 0.24, None),
        (-11.02, 1.0, 1.84665),  # 5
        (-13.51, 0.54, None),
        (-109.76, 2.8, 1.48749),
        (-11.25, 0.5, None),
        (0.0, d9, None),
        (-75.2, 2.8, 1.73077),  # 10
        (-41.06, 4.92, None),
        (-10.17, 1.5, 1.77249),
        (-41.89, d13, None),  # 13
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
