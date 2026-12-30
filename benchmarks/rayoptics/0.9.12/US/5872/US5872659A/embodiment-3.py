"""Zoom lens, 14 elements, 22.5 to 160 mm, f/4.6 to 7.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d20, d23, d27
    1: (1.535, 17.712, 3.854, 6.194, 20.99488),
    2: (19.169, 7.15, 0.544, 5.269, 44.171081),
    3: (32.331, 0.7, 0.491, 4.095, 67.952475),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 6.6882e-06, 4.5599e-08, -9.4297e-10, 6.3093e-12, -1.3374e-14),
    19: (0.0, -3.1396e-05, 1.8607e-07, -4.5737e-10, -2.1406e-11, 4.9037e-13),
    20: (0.0, 5.5693e-05, 4.086e-07, 8.7946e-10, 3.3535e-11, 1.1952e-12),
    24: (0.0, -4.8909e-05, -5.3447e-07, -4.7514e-09, 2.6843e-11, -2.2734e-13),
    25: (0.0, -3.419e-05, -5.4409e-07, -3.466e-10, -4.1001e-11, 1.1274e-13),
}  # fmt: skip


def rows(d5, d13, d20, d23, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (81.93, 4.233, 1.8335),  # 1
        (59.272, 8.416, 1.4931),
        (-508.226, 0.1, None),
        (42.314, 4.849, 1.4931),
        (127.549, d5, None),  # 5
        (56.729, 0.8, 1.7725),
        (13.802, 5.572, None),
        (-32.726, 2.391, 1.7725),
        (198.807, 0.896, None),
        (29.251, 2.533, 1.8335),  # 10
        (-160.659, 1.231, None),
        (-22.548, 2.188, 1.7545),
        (-819.679, d13, None),
        (0.0, 0.8, None),
        (12.796, 5.311, 1.48749),  # 15
        (-36.857, 0.1, None),
        (15.851, 3.245, 1.48749),
        (42.707, 1.394, None),
        (-22.205, 4.303, 1.834),
        (45.319, d20, None),  # 20
        (27.251, 3.36, 1.48749),
        (-16.437, 3.306, 1.8335),
        (-24.971, d23, None),
        (-34.642, 1.766, 1.84666),
        (-20.952, 1.309, None),  # 25
        (-14.232, 0.8, 1.7545),
        (-29.523, d27, None),  # 27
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
