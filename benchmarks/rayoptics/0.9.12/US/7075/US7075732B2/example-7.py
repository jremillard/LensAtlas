"""Zoom lens, 7 elements, 7.84 to 30.176 mm, f/2.8 to 4.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.39  # no value depends on it

POSITIONS = {  # d4, d12, d14, d18
    1: (29.24, 3.55, 5.04, 0.6543382),
    2: (12.49, 13.22, 4.0, 0.6206099),
    3: (3.1, 28.68, 4.1, 0.5839193),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-0.581, -9.74609e-11, 6.60366e-08, -1.64695e-09),
    6: (0.0, -3.89622e-05, -2.55361e-07, 0.0),
}  # fmt: skip


def rows(d4, d12, d14, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (110.048, 2.0, 1.804),  # 1
        (8.847, 3.52, None),
        (15.019, 2.6, 1.80518),
        (34.932, d4, None),
        (0.0, 0.3, None),  # 5
        (17.789, 1.92, 1.6935),
        (-62.142, 0.1, None),
        (7.284, 2.3, 1.618),
        (15.673, 2.5, 1.84666),
        (5.221, 2.6, None),  # 10
        (29.011, 1.15, 1.51742),
        (482171.189, d12, None),
        (26.0, 2.47, 1.48749),
        (-26.0, d14, None),
        (0.0, 0.96, 1.54771),  # 15
        (0.0, 0.6, None),
        (0.0, 0.5, 1.51633),
        (0.0, d18, None),  # 18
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
