"""Zoom lens, 7 elements, 7.95 to 22.72 mm, f/2.8 to 5.01. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.4  # no value depends on it

POSITIONS = {  # d4, d10, d12, d14
    1: (19.618, 8.415, 3.02, 1.408658),
    2: (7.869, 17.781, 1.827, 1.407284),
    3: (2.948, 25.946, 1.804, 1.408935),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.795625, 2.45386e-05, 6.08104e-07, -2.37189e-08, 2.29752e-10),
    6: (-3.602351, -3.13322e-05, -4.86705e-06, -3.04382e-07, 7.53285e-09),
}  # fmt: skip


def rows(d4, d10, d12, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (250.0, 1.5, 1.8043),  # 1
        (6.762, 2.33, None),
        (12.524, 2.33, 1.847),
        (46.974, d4, None),
        (0.0, 0.6, None),  # 5
        (10.12, 3.5, 1.5145),
        (-18.162, 0.36, None),
        (13.992, 2.34, 1.835),
        (-7.02, 0.6, 1.6727),
        (5.5, d10, None),  # 10
        (20.569, 2.16, 1.5168),
        (-40.272, d12, None),
        (0.0, 3.0, 1.5168),
        (0.0, d14, None),  # 14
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
