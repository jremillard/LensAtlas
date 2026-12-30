"""Zoom lens, 8 elements, 4.1 to 11.9 mm, f/2.8 to 5.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.21  # no value depends on it

POSITIONS = {  # d2, d6, d11, d13, d15, d17
    1: (1.58, 8.83, 0.7, 3.3, 0.8, 2.54572),
    2: (4.3, 1.98, 2.28, 1.72, 4.93, 2.495761),
    3: (3.14, 0.8, 3.2, 0.8, 7.27, 2.436562),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 0.000508068, 6.0987e-05, -3.56496e-06, 2.56696e-07),
    15: (0.0, 0.002314, 0.000128871, -2.61705e-05, 2.00178e-06),
}  # fmt: skip


def rows(d2, d6, d11, d13, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (14.611, 1.0, 1.615706),  # 1
        (7.441, d2, None),
        (18.502, 1.0, 1.681771),
        (4.101, 1.23, None),
        (7.347, 1.54, 1.847),  # 5
        (8.024, d6, None),
        (14.161, 1.53, 1.493392),
        (-9.458, 0.2, None),
        (5.043, 1.54, 1.487),
        (51.806, 0.7, None),  # 10
        (0.0, d11, None),
        (-12.871, 1.0, 1.787723),
        (13.916, d13, None),
        (6.224, 1.52, 1.583126),
        (-176.009, d15, None),  # 15
        (0.0, 3.0, 1.51633),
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
