"""Zoom lens with an aspheric front lens, 36 to 68 mm, embodiment 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d19
    1: (48.091, 43.186216),
    2: (25.417, 54.884775),
    3: (12.798, 67.181911),
}

ASPHERES = {  # surface: K, A6, A8, A10
    4: (-0.55, 8.078e-10, 0.0, 6e-16),
}  # fmt: skip


def rows(d4, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (230.342, 7.0, 1.69895),  # 1
        (-202.742, 1.5, None),
        (-194.411, 1.493, 1.7481),
        (37.731, d4, None),
        (59.25, 1.2, 1.7409),  # 5
        (32.104, 3.6, None),
        (31.99, 7.0, 1.62041),
        (-66.819, 0.5, None),
        (22.986, 5.0, 1.62041),
        (-54.14, 1.2, 1.744),  # 10
        (47.588, 10.048, None),
        (-50.947, 1.5, 1.7495),
        (26.694, 4.0, None),
        (-151.83, 2.0, 1.79504),
        (-35.0, 1.0, 1.80411),  # 15
        (-41.303, 0.2, None),
        (99.411, 4.5, 1.77279),
        (-14.213, 1.7, 1.72342),
        (-133.381, d19, None),  # 19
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
                coefs=[0.0, 0.0, *terms],  # starts with r^2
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
