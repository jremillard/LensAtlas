"""Zoom lens, 11 elements, 36.26 to 133 mm, f/3.6 to 8.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d17, d23
    1: (26.91, 8.53, 13.81725),
    2: (9.2, 3.85, 41.59929),
    3: (2.23, 0.86, 80.87202),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -1.67165e-05, -2.59916e-08, -1.86464e-10, 2.69112e-13),
}  # fmt: skip


def rows(d6, d17, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (52.72, 1.2, 1.816),  # 1
        (31.48, 4.0, None),
        (-163.89, 1.2, 1.7725),
        (44.88, 0.15, None),
        (19.2, 3.0, 1.64769),  # 5
        (34.68, d6, None),
        (87.36, 2.8, 1.497),
        (-34.28, 0.15, None),
        (33.44, 1.8, 1.497),
        (87.98, 0.15, None),  # 10
        (12.07, 3.0, 1.497),
        (25.37, 3.0, None),
        (0.0, 0.8, None),
        (-85.21, 2.0, 1.834),
        (14.01, 0.61, None),  # 15
        (21.22, 2.6, 1.56732),
        (-29.97, d17, None),
        (-25.51, 2.7, 1.64769),
        (-14.95, 2.87, None),
        (-14.06, 1.2, 1.804),  # 20
        (-26.35, 1.72, None),
        (-14.17, 1.2, 1.6968),
        (-23.08, d23, None),  # 23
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
