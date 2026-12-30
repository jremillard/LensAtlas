"""Zoom lens, 15 elements, 9.1 to 71.7 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 0.45  # no value depends on it

POSITIONS = {  # d7, d13, d17, d29
    1: (1.5, 18.3861, 17.8087, 13.895534),
    2: (19.9393, 2.298, 15.4575, 13.895545),
    3: (29.8404, 6.7145, 1.2, 13.859672),
}

ASPHERES = {  # surface: K, A4, A6
    14: (0.0, 3.1322e-05, 1.1608e-07),
    19: (0.0, -4.093e-05, -5.4779e-07),
    22: (0.0, -7.4567e-05, 2.6627e-07),
    25: (0.0, 5.8984e-05, 6.2966e-07),
}  # fmt: skip


def rows(d7, d13, d17, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (87.5699, 1.9, 1.84666),  # 1
        (52.5224, 6.0, 1.48749),
        (286.3686, 0.1, None),
        (55.0921, 5.2, 1.497),
        (-3155.7128, 0.1, None),  # 5
        (34.6968, 4.1044, 1.497),
        (73.0856, d7, None),
        (80.4134, 1.0, 1.741),
        (12.1471, 5.1, None),
        (-187.9869, 1.0, 1.741),  # 10
        (26.8725, 0.2, None),
        (18.9675, 3.2042, 1.78472),
        (161.1782, d13, None),
        (-15.7363, 1.0, 1.497),
        (45.3666, 0.5, None),  # 15
        (-211.5343, 1.4, 1.74077),
        (-63.4673, d17, None),
        (0.0, 1.0, None),
        (13.559, 4.2, 1.618),
        (-19.6267, 0.8, 1.6668),  # 20
        (-143.1055, 0.1, None),
        (16.4577, 2.4876, 1.618),
        (-75.5136, 0.1, None),
        (17.8448, 1.3774, 1.6727),
        (8.6379, 2.4661, None),  # 25
        (30.3018, 1.0, 1.7847),
        (16.1955, 2.498, None),
        (-87.9256, 1.6, 1.618),
        (-18.2255, d29, None),  # 29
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
