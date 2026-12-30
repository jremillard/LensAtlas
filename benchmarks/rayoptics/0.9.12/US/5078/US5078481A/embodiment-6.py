"""Zoom lens, 12 elements, 36.2 to 194.03 mm, f/4.1 to 9.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d13, d19, d25
    1: (52.43, 13.1, 0.44, 9.28629),
    2: (11.75, 12.13, 18.49, 21.86102),
    3: (0.73, 10.53, 22.26, 64.27653),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    18: (0.0, 1.68e-05, 1.53e-07, -4.36e-09, 4.43e-11, -6.44e-14, 2.03e-15, -4.06e-17),
}  # fmt: skip


def rows(d4, d13, d19, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (-149.18, 1.44, 1.6968),  # 1
        (46.98, 0.19, None),
        (32.88, 3.76, 1.69895),
        (43.35, d4, None),
        (41.67, 2.85, 1.56013),  # 5
        (-329.64, 0.18, None),
        (24.65, 4.78, 1.56013),
        (254.11, 1.96, None),
        (-76.23, 7.56, 1.84666),
        (57.9, 2.32, None),  # 10
        (123.93, 4.08, 1.70154),
        (-79.81, 1.2, None),
        (0.0, d13, None),
        (63.98, 3.02, 1.60729),
        (-22.78, 0.76, None),  # 15
        (-23.64, 1.21, 1.757),
        (-41.91, 1.7, None),
        (-15.49, 1.52, 1.7725),
        (-54.08, d19, None),
        (-1187.44, 5.13, 1.66998),  # 20
        (-21.99, 0.14, None),
        (-81.14, 1.3, 1.834),
        (281.16, 5.65, None),
        (-15.26, 1.52, 1.62299),
        (-40.14, d25, None),  # 25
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
