"""Projection zoom lens, 14 elements, 13 to 19.6 mm, f/2.58 to 3.24. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 20
EPD = 0.65  # no value depends on it

POSITIONS = {  # d6, d13, d15, d20, d27
    1: (6.94, 8.77, 5.94, 1.63, 32.027),
    2: (7.75, 3.46, 3.75, 2.71, 37.589),
    3: (6.42, 0.87, 0.8, 3.77, 43.362),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (0.0, 7.1278e-05, -1.3779e-07, 2.1969e-10, -8.1224e-14, -3.562e-16, 8.9636e-19, -8.2594e-22),
    4: (0.0, 6.8878e-05, -7.0317e-08, -1.0845e-10, 6.0146e-13, 4.0237e-16, -3.7571e-18, 2.8327e-21),
    24: (-24.99980522, -0.00014278, -8.3692e-08, -1.9649e-10, -2.5088e-11, 0.0, 0.0, 0.0),
    25: (24.99841672, -0.00010001, 2.5181e-25, -2.9106e-27, -9.2147e-12, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d13, d15, d20, d27):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (43.101, 2.3, 1.84666),  # 1
        (26.644, 6.57, None),
        (-63.36, 4.0, 1.53159),
        (-159.546, 4.07, None),
        (87.28, 2.0, 1.8),  # 5
        (25.379, d6, None),
        (56.387, 6.04, 1.84666),
        (-61.866, 0.42, None),
        (709.69, 1.73, 1.59282),
        (16.806, 6.76, None),  # 10
        (-36.026, 4.75, 1.64769),
        (-15.954, 2.68, 1.7432),
        (-89.316, d13, None),
        (50.994, 6.0, 1.744),
        (-568.983, d15, None),  # 15
        (30.458, 3.72, 1.59282),
        (235.776, 9.57, None),
        (24.379, 3.92, 1.497),
        (-74.932, 0.3, None),
        (0.0, d20, None),  # 20
        (-56.659, 1.6, 1.834),
        (12.444, 4.25, 1.48749),
        (-86.589, 1.45, None),
        (-78.006, 2.04, 1.58913),
        (-201.757, 1.25, None),  # 25
        (91.864, 6.0, 1.497),
        (-19.104, d27, None),
        (0.0, 1.0, 1.5168),
        (0.0, 0.0, None),  # 29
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
