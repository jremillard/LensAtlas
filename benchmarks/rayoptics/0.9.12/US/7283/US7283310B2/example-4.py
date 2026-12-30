"""Zoom lens, 9 elements, 7.823 to 31.181 mm, f/2.8 to 4.28. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.39  # no value depends on it

POSITIONS = {  # d2, d8, d15, d17
    1: (0.8, 19.1, 8.45, 1.94),
    2: (10.32, 8.7, 10.63, 3.58),
    3: (16.18, 1.81, 17.69, 4.37),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (-1.005, 3.59202e-09, 1.6964e-08, -1.84829e-08),
    11: (-8.581, -2.03082e-11, 4.48326e-10, 0.0),
    16: (0.002, -3.12266e-10, 1.67936e-08, 9.76314e-09),
}  # fmt: skip


def rows(d2, d8, d15, d17):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (25.729, 3.3, 1.48749),  # 1
        (-195211.986, d2, None),
        (62.315, 0.85, 1.883),
        (8.171, 2.0, None),
        (11064.958, 0.8, 1.72916),  # 5
        (16.294, 1.15, None),
        (13.261, 2.2, 1.84666),
        (54.781, d8, None),
        (0.0, 1.0, None),
        (11.449, 2.4, 1.6935),  # 10
        (-24.146, 0.1, None),
        (5.5, 2.6, 1.48749),
        (18.893, 0.01, 1.56384),
        (18.893, 0.8, 1.84666),
        (4.313, d15, None),  # 15
        (19.027, 2.2, 1.84666),
        (-12117.666, d17, None),
        (0.0, 0.95, 1.54771),
        (0.0, 0.6, None),
        (0.0, 0.5, 1.51633),  # 20
        (0.0, 0.59, None),  # 21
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
