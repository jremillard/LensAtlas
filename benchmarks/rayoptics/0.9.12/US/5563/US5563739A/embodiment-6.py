"""Zoom lens, 8 elements, 28.8 to 77.6 mm, f/3.6 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d16, d17
    1: (39.3853, 0.0, 42.6827),
    2: (13.3594, 7.0, 52.6485),
    3: (0.7843, 14.0, 67.7359),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-3.1713, 5.3206e-06, 6.922e-09, -9.3251e-12, 8.571e-14),
}  # fmt: skip


def rows(d7, d16, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (88.29, 1.7, 1.88067),  # 1
        (22.085, 6.7, None),
        (148.413, 0.03, 1.49521),
        (82.0, 1.7, 1.88067),
        (35.649, 2.04, None),  # 5
        (33.494, 5.3, 1.79504),
        (427.378, d7, None),
        (0.0, 0.0, None),
        (24.453, 3.9, 1.48749),
        (-484.479, 0.1, None),  # 10
        (19.112, 3.0, 1.62014),
        (59.638, 4.5, None),
        (-166.912, 3.45, 1.79504),
        (14.959, 1.2, None),
        (32.079, 4.0, 1.66446),  # 15
        (-57.122, d16, None),
        (0.0, d17, None),  # 17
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
