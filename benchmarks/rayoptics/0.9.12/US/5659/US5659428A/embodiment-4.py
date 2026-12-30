"""Zoom lens, 6 elements, 28.7 to 77.5 mm, f/3.6 to 8.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8, d12
    1: (19.04, 9.725, 9.457873),
    2: (13.941, 3.962, 30.472528),
    3: (4.052, 3.6, 45.240509),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12
    7: (0.0, 0.0, 0.00041138, 0.0, 1.6208e-06, 0.0, -3.5351e-08, 0.0, -3.2191e-10, 0.0, 0.0),
    8: (0.0, 0.0, 0.00051772, 0.0, 4.1869e-06, 0.0, 3.0548e-08, 0.0, 1.4342e-10, 0.0, 0.0),
    9: (0.0, 5.5964e-05, 5.7015e-05, -1.6593e-06, -3.1963e-07, -3.4509e-08, 4.0595e-08, -2.1819e-09, -9.9837e-11, -1.5082e-12, 7.9424e-13),
}  # fmt: skip


def rows(d4, d8, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (-162.844, 1.0, 1.801),  # 1
        (18.91, 1.131, None),
        (21.538, 5.0, 1.8075),
        (85.222, d4, None),
        (8.644, 5.0, 1.48749),  # 5
        (-26.098, 0.627, None),
        (-12.255, 2.8, 1.7569),
        (-23.577, d8, None),
        (-19.973, 3.35, 1.5834),
        (-15.799, 4.6, None),  # 10
        (-10.0, 1.0, 1.618),
        (-50.713, d12, None),  # 12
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
