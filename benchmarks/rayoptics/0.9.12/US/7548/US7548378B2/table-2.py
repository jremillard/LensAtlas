"""Zoom projection lens, 15 elements, 15.88 to 30.74 mm, f/2.29 to 3.22. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17  # not given in the patent
EPD = 0.79  # no value depends on it

POSITIONS = {  # d2, d11, d15, d26, d30
    1: (1.37, 5.28, 24.83, 34.0, 0.5072711),
    2: (6.54, 4.26, 11.72, 42.95, 0.5203119),
    3: (4.02, 3.58, 0.79, 57.09, 0.5132538),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (2.43935, 4.26893e-05, -1.16324e-07, 1.32168e-09, -8.13896e-12, 2.73743e-14),
    19: (5.8241, 3.1796e-05, -1.593e-09, 7.195969e-11, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d11, d15, d26, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (109.726, 2.22, 1.5168),  # 1
        (0.0, d2, None),
        (148.237, 2.0, 1.8061),
        (15.622, 5.41, None),
        (-28.28, 1.5, 1.834),  # 5
        (28.142, 4.99, 1.6727),
        (-21.104, 1.24, None),
        (-14.635, 1.95, 1.834),
        (-30.07, 0.2, None),
        (-578.19, 2.52, 1.78472),  # 10
        (-36.505, d11, None),
        (-15.401, 1.4, 1.62041),
        (-21.383, 0.2, None),
        (192.37, 1.97, 1.56883),
        (-114.444, d15, None),  # 15
        (25.468, 5.97, 1.497),
        (-52.448, 4.81, None),
        (66.245, 3.0, 1.58913),
        (-47.282, 1.13, None),
        (-28.049, 2.08, 1.8042),  # 20
        (74.217, 7.09, None),
        (-77.515, 3.07, 1.734),
        (-26.244, 0.2, None),
        (180.808, 1.4, 1.834),
        (21.233, 6.95, 1.497),  # 25
        (-34.457, d26, None),
        (-100.0, 3.0, 1.7725),
        (-44.0, 0.66, None),
        (0.0, 3.0, 1.48745),
        (0.0, d30, None),  # 30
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
