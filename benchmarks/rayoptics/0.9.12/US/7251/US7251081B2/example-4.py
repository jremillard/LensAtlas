"""Zoom lens, 12 elements, 5.57 to 52.5 mm, f/2.7 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.28  # no value depends on it

POSITIONS = {  # d5, d10, d15, d20, d26
    1: (1.2274, 19.85241, 7.98445, 2.2065, 0.531207),
    2: (14.89085, 5.59456, 3.21186, 19.91373, 0.531471),
    3: (19.39413, 2.60096, 2.30792, 29.81295, 0.531666),
}

ASPHERES = {  # surface: K, A6, A8
    8: (0.2175, -2.766e-06, -2.9352e-09),
    17: (-1.3265, -1.3349e-07, -3.0406e-10),
}  # fmt: skip


def rows(d5, d10, d15, d20, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (50.9297, 1.0, 1.80384),  # 1
        (21.7394, 3.5, 1.696797),
        (159.728, 0.1, None),
        (28.2085, 2.0, 1.49782),
        (515.6394, d5, None),  # 5
        (43.8393, 1.1, 1.882997),
        (7.2537, 2.9, None),
        (-11.6415, 1.0, 1.5168),
        (9.261, 2.1, 1.808095),
        (85.9378, d10, None),  # 10
        (0.0, 0.5, None),
        (12.3859, 2.0, 1.49782),
        (-16.937, 2.3, None),
        (-9.2792, 1.0, 1.84666),
        (-16.622, d15, None),  # 15
        (64.7278, 1.9, 1.80432),
        (-15.9612, 0.1, None),
        (8.1828, 3.2, 1.49782),
        (-17.6201, 1.0, 1.882997),
        (8.7793, d20, None),  # 20
        (11.1172, 1.7, 1.531717),
        (42.3486, 4.55, None),
        (0.0, 1.5, 1.54437),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.5168),  # 25
        (0.0, d26, None),  # 26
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
