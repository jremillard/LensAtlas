"""Zoom projection lens, 13 elements, 15.92 to 30.69 mm, f/2.29 to 3.19. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14  # not given in the patent
EPD = 0.8  # no value depends on it

POSITIONS = {  # d2, d11, d13, d24, d26
    1: (1.0, 2.1, 23.24, 34.0, 0.5001595),
    2: (6.04, 1.54, 10.7, 42.06, 0.489326),
    3: (3.77, 1.0, 0.79, 54.78, 0.4706347),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-2.53434, 3.6124e-05, -9.82221e-08, 1.05387e-09, -5.98558e-12, 1.87008e-14),
    19: (7.22063, 3.69502e-05, 3.36841e-08, -7.90594e-11, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d11, d13, d24, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (135.483, 2.27, 1.48749),  # 1
        (-400.0, d2, None),
        (98.721, 2.0, 1.8061),
        (14.21, 6.76, None),
        (-27.725, 1.5, 1.67003),  # 5
        (43.044, 3.75, 1.7552),
        (-25.981, 1.74, None),
        (-13.54, 1.4, 1.8042),
        (-37.782, 0.2, None),
        (-576.704, 2.33, 1.48749),  # 10
        (-41.043, d11, None),
        (-193.387, 2.24, 1.54814),
        (-38.212, d13, None),
        (22.762, 5.46, 1.497),
        (-55.147, 0.32, None),  # 15
        (122.857, 2.0, 1.48749),
        (180.172, 5.45, None),
        (-23.819, 2.0, 1.8061),
        (-57.913, 3.88, None),
        (331.465, 4.28, 1.58144),  # 20
        (-22.564, 0.2, None),
        (-193.633, 1.4, 1.801),
        (20.462, 6.7, 1.497),
        (-31.335, d24, None),
        (0.0, 3.0, 1.48745),  # 25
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
