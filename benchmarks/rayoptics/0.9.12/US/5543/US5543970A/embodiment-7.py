"""Zoom lens, 7 elements, 52.5 to 9.25 mm, f/2.21 to 1.63. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d8, d9, d15, d17
    1: (29.588, 1.4, 5.2, 5.0, 13.854098),
    2: (14.374, 16.615, 2.472, 7.728, 13.853402),
    3: (2.0, 28.988, 5.092, 5.108, 13.853075),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, -0.00011201, -1.2401e-07, -2.0029e-08),
    11: (0.0, 4.6016e-05, 1.5437e-08, 4.424e-10),
    15: (0.0, 2.26e-05, 1.0442e-07, 9.573e-11),
}  # fmt: skip


def rows(d4, d8, d9, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (29.9, 1.5, 1.84666),  # 1
        (20.516, 1.4, None),
        (21.94, 5.1, 1.713),
        (557.631, d4, None),
        (-96.505, 1.2, 1.7725),  # 5
        (8.387, 3.7, None),
        (67.547, 1.9, 1.84666),
        (-101.241, d8, None),
        (0.0, d9, None),
        (63.966, 3.0, 1.713),  # 10
        (-31.391, 7.5, None),
        (-191.234, 1.3, 1.84666),
        (23.352, 1.3, None),
        (24.795, 5.7, 1.618),
        (-15.497, d15, None),  # 15
        (0.0, 5.0, 1.5168),
        (0.0, d17, None),  # 17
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
