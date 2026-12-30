"""Zoom lens, 11 elements, 21.3 to 29.5 mm, f/3.6 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d17, d21
    1: (7.56, 11.31, 6.537853),
    2: (4.54, 10.01, 10.540509),
    3: (2.63, 8.71, 14.534561),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -2.38e-06, -1.83e-07, 2.49e-09, -9.68e-12),
}  # fmt: skip


def rows(d6, d17, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (69.48, 1.3, 1.834),  # 1
        (14.49, 4.45, None),
        (-1660.67, 1.2, 1.58313),
        (33.96, 1.72, None),
        (19.42, 2.5, 1.80518),  # 5
        (42.54, d6, None),
        (56.58, 2.2, 1.60738),
        (-33.38, 1.24, None),
        (0.0, 0.46, None),
        (17.88, 4.6, 1.6393),  # 10
        (-13.01, 2.1, 1.8061),
        (53.04, 0.25, None),
        (26.08, 3.3, 1.6968),
        (-22.28, 1.0, 1.80518),
        (16.65, 1.15, None),  # 15
        (215.06, 2.1, 1.6668),
        (-16.91, d17, None),
        (-41.97, 2.2, 1.69895),
        (-24.59, 3.59, None),
        (-13.08, 1.0, 1.713),  # 20
        (-35.54, d21, None),  # 21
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
