"""Zoom lens, 11 elements, 24.9 to 34 mm, f/3.6 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d17, d18, d22
    1: (6.65, -0.5, 12.81, 9.263966),
    2: (4.19, 2.73, 8.15, 13.903244),
    3: (2.64, 5.95, 3.48, 18.578293),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 1.76e-05, -1.57e-07, 2.15e-09, -8.64e-12),
}  # fmt: skip


def rows(d6, d17, d18, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (71.73, 1.24, 1.834),  # 1
        (14.23, 3.76, None),
        (-199.96, 1.02, 1.58313),
        (48.96, 1.76, None),
        (19.67, 2.84, 1.80518),  # 5
        (40.89, d6, None),
        (52.66, 1.9, 1.60738),
        (-36.42, 1.24, None),
        (0.0, 0.46, None),
        (17.66, 4.58, 1.6393),  # 10
        (-12.85, 2.1, 1.8061),
        (52.95, 0.16, None),
        (25.98, 3.27, 1.6968),
        (-29.01, 0.85, 1.80518),
        (16.7, 1.15, None),  # 15
        (407.9, 1.9, 1.6668),
        (-17.39, d17, None),
        (0.0, d18, None),
        (-33.35, 1.91, 1.69895),
        (-22.48, 3.14, None),  # 20
        (-12.96, 0.92, 1.713),
        (-30.45, d22, None),  # 22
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
