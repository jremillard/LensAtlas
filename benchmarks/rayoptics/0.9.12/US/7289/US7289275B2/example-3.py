"""Zoom lens, 7 elements, 5.15 to 19.4 mm, f/3.14 to 6.98. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.26  # no value depends on it

POSITIONS = {  # d4, d12, d14, d16
    1: (17.24, 2.69, 5.54, 0.748029),
    2: (3.68, 19.77, 3.42, 0.731448),
    3: (2.41, 24.64, 2.76, 0.729317),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.61834, 0.00140026, -1.85711e-05, 9.56155e-07, -2.06096e-08),
}  # fmt: skip


def rows(d4, d12, d14, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (37.036, 1.2, 1.68343),  # 1
        (4.5, 3.26, None),
        (8.896, 2.0, 1.84666),
        (14.947, d4, None),
        (0.0, 0.7, None),  # 5
        (9.411, 1.85, 1.51633),
        (-41.935, 0.28, None),
        (6.373, 2.05, 1.603112),
        (-10.716, 2.05, 1.834),
        (5.161, 0.83, None),  # 10
        (28.615, 1.5, 1.603112),
        (-14.456, d12, None),
        (31.147, 1.25, 1.712995),
        (-28.821, d14, None),
        (0.0, 0.81, 1.51633),  # 15
        (0.0, d16, None),  # 16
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
