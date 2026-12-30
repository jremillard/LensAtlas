"""Zoom lens, 8 elements, 39.17 to 104.86 mm, f/3.9 to 8.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d11, d15
    1: (4.06, 17.37, 5.788398),
    2: (11.04, 7.76, 26.28829),
    3: (17.17, 1.14, 55.998748),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.187, 3.85e-05, 1.35e-08, 8.86e-11, 6.34e-12),
}  # fmt: skip


def rows(d4, d11, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (-46.0, 1.2, 1.80518),  # 1
        (-88.96, 0.15, None),
        (31.29, 3.0, 1.48749),
        (-71.32, d4, None),
        (0.0, 2.0, None),  # 5
        (-19.63, 0.6, 1.60311),
        (13.63, 1.75, 1.834),
        (142.88, 4.14, None),
        (25.17, 1.1, 1.72825),
        (11.07, 4.8, 1.58313),  # 10
        (-24.07, d11, None),
        (-17.15, 3.2, 1.84666),
        (-15.91, 3.4, None),
        (-18.92, 1.7, 1.713),
        (453.5, d15, None),  # 15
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
