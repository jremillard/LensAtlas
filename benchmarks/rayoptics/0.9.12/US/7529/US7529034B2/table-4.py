"""Zoom projection lens, 13 elements, 15.98 to 30.93 mm, f/2.29 to 3.35. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11  # not given in the patent
EPD = 0.8  # no value depends on it

POSITIONS = {  # d7, d10, d21, d25
    1: (2.29, 28.21, 34.0, 0.4963851),
    2: (2.54, 12.25, 43.78, 0.4898186),
    3: (2.63, 0.79, 57.67, 0.4537082),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (1.66199, 4.01051e-05, -9.65463e-08, 1.57726e-09, -1.02685e-11, 3.51916e-14),
    16: (4.61791, 2.41819e-05, 1.00152e-08, -5.2897e-12, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d10, d21, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (54.473, 2.0, 1.81474),  # 1
        (14.362, 6.3, None),
        (-38.457, 3.0, 1.8042),
        (52.089, 4.52, 1.80518),
        (-39.501, 2.42, None),  # 5
        (-12.744, 1.4, 1.8042),
        (-24.646, d7, None),
        (630.073, 4.6, 1.6131),
        (-15.737, 1.2, 1.8061),
        (-27.868, d10, None),  # 10
        (24.001, 6.48, 1.497),
        (-59.38, 0.2, None),
        (55.599, 2.1, 1.48749),
        (120.246, 4.8, None),
        (-33.053, 4.5, 1.80139),  # 15
        (-75.538, 4.71, None),
        (-79.537, 5.91, 1.60342),
        (-27.558, 0.2, None),
        (-513.387, 1.4, 1.801),
        (19.948, 7.24, 1.497),  # 20
        (-34.468, d21, None),
        (-100.0, 3.0, 1.7725),
        (-44.0, 0.66, None),
        (0.0, 3.0, 1.48745),
        (0.0, d25, None),  # 25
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
