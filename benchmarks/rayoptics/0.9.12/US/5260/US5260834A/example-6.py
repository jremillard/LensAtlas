"""Zoom lens, 8 elements, 10.3 to 26.19 mm, f/2.06 to 3.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.51  # no value depends on it

POSITIONS = {  # d4, d9, d10, d16, d21
    1: (1.0, 6.325, 6.577, 8.136, 1.290067),
    2: (4.146, 3.179, 4.616, 10.097, 1.29),
    3: (6.325, 1.0, 1.8, 12.913, 1.289802),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, -0.0004453, -1.1465e-06, -9.79e-08),
    16: (0.0, -9.4684e-05, 6.9271e-06, -5.5011e-07),
}  # fmt: skip


def rows(d4, d9, d10, d16, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (17.3245, 1.1, 1.84666),  # 1
        (11.8868, 0.42, None),
        (15.0103, 3.2, 1.6968),
        (-44.9603, d4, None),
        (-37.4832, 0.9, 1.801),  # 5
        (9.1832, 1.47, None),
        (-9.4743, 0.8, 1.58267),
        (10.995, 2.0, 1.84666),
        (-35.9264, d9, None),
        (0.0, d10, None),  # 10
        (7.6006, 5.0, 1.58913),
        (-19.0955, 0.15, None),
        (13.1572, 0.8, 1.84666),
        (6.2559, 1.64, None),
        (30.5774, 2.9, 1.60311),  # 15
        (-25.8351, d16, None),
        (0.0, 1.6, 1.51633),
        (0.0, 4.4, 1.54771),
        (0.0, 0.5, None),
        (0.0, 0.6, 1.51633),  # 20
        (0.0, d21, None),  # 21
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
