"""Zoom lens, 10 elements, 2.255 to 21.3154 mm, f/1.7 to 2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.11  # no value depends on it

POSITIONS = {  # d5, d10, d13, d17, d19
    1: (0.77, 8.8922, 3.9433, 4.2589, 1.190137),
    2: (7.7987, 1.8636, 1.3145, 6.8877, 1.190034),
    3: (8.7622, 0.9, 1.8267, 6.3755, 1.17959),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -6.58e-06, -2.063e-07, 0.0, 0.0),
    11: (0.0, -0.0004352, 1.329e-05, -9.963e-06, 8.832e-07),
    14: (0.0, -0.001439, -5.343e-06, 6.045e-06, -7.214e-07),
}  # fmt: skip


def rows(d5, d10, d13, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (49.7268, 0.85, 1.84666),  # 1
        (15.6957, 2.7439, 1.58913),
        (-36.3411, 0.2, None),
        (10.0642, 1.9019, 1.6935),
        (31.4532, d5, None),  # 5
        (46.3108, 0.6, 1.835),
        (3.499, 1.3895, None),
        (-4.5693, 0.6, 1.7725),
        (4.1432, 1.222, 1.84666),
        (-63.731, d10, None),  # 10
        (8.1389, 1.0752, 1.58313),
        (-71.35, 2.0, None),
        (0.0, d13, None),
        (7.6725, 0.9818, 1.58313),
        (0.0, 0.6, 1.84666),  # 15
        (6.574, 1.7577, 1.6968),
        (-8.1483, d17, None),
        (0.0, 1.2, 1.5168),
        (0.0, d19, None),  # 19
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
