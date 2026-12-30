"""Zoom lens, 4 elements, 3.12693 to 8.05103 mm, f/2.8201 to 4.8293. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.16  # no value depends on it

POSITIONS = {  # d2, d7, d11, d12
    1: (4.57449, 0.70324, 0.30205, 0.000127),
    2: (2.39301, 2.0023, 0.31424, -0.006317),
    3: (0.77046, 4.51175, 0.30157, 0.006138),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, -0.020716, 0.0035101, -0.00020021),
    2: (0.0, -0.02882, 0.0070639, -0.00049068),
    4: (-3.7238, 0.0201, -0.00090986, 0.0),
    5: (0.0, 0.012516, 0.0027283, -0.00045918),
    7: (3.32, -0.0044575, -0.0047766, 4.8172e-05),
    9: (-1.8885, 0.016837, -0.0040368, 0.00027254),
}  # fmt: skip


def rows(d2, d7, d11, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (-35.1212, 0.8057, 1.52542),  # 1
        (3.8887, d2, None),
        (0.0, 0.6307, None),
        (2.463, 1.3771, 1.52542),
        (-3.3002, 0.9651, None),  # 5
        (-7.7807, 1.2085, 1.60687),
        (3.2153, d7, None),
        (232.0586, 1.199, 1.52542),
        (-3.1595, 0.8, None),
        (0.0, 0.5, 1.51633),  # 10
        (0.0, d11, None),
        (0.0, d12, None),  # 12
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
