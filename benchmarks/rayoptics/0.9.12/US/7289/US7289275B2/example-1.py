"""Zoom lens, 7 elements, 5.5 to 17.28 mm, f/2.9 to 5.24. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.28  # no value depends on it

POSITIONS = {  # d4, d12, d14, d16
    1: (19.11, 4.06, 4.71, 0.496925),
    2: (3.2, 13.91, 4.36, 2.977235),
    3: (3.22, 19.62, 3.92, 0.494323),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.57051, 0.0010004, 2.52797e-06, -2.11744e-07, 5.48035e-09),
}  # fmt: skip


def rows(d4, d12, d14, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (49.729, 1.5, 1.68343),  # 1
        (4.941, 2.8, None),
        (8.81, 1.7, 1.84666),
        (14.324, d4, None),
        (0.0, 0.7, None),  # 5
        (14.614, 1.75, 1.696797),
        (-47.546, 0.1, None),
        (6.508, 2.35, 1.603112),
        (-14.435, 1.85, 1.8061),
        (5.344, 1.36, None),  # 10
        (44.265, 1.5, 1.772499),
        (-20.712, d12, None),
        (17.6, 1.5, 1.48749),
        (-37.974, d14, None),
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
