"""Zoom lens, 8 elements, 2.48 to 7.5 mm, f/1.35 to 1.93. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.12  # no value depends on it

POSITIONS = {  # d6, d7, d11, d14, d16, d18
    1: (24.75, 8.15, 0.6, 3.25, 2.79, 1.2465),
    2: (9.57, 5.54, 0.4, 3.55, 5.29, 1.24904),
    3: (3.04, 1.7, 0.98, 2.72, 9.39, 1.24533),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (-1.98534, -0.000131792, -3.36609e-07, -9.73949e-09),
}  # fmt: skip


def rows(d6, d7, d11, d14, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (26.683, 1.5, 1.883),  # 1
        (9.075, 8.27, None),
        (-30.639, 0.85, 1.6779),
        (13.19, 1.0, None),
        (15.539, 2.74, 1.92286),  # 5
        (40.106, d6, None),
        (0.0, d7, None),
        (23.673, 2.1, 1.6935),
        (43.821, 0.4, None),
        (15.18, 3.79, 1.59282),  # 10
        (-18.44, d11, None),
        (12.203, 3.2, 1.6968),
        (-19.139, 0.7, 1.72151),
        (6.799, d14, None),
        (13.812, 2.2, 1.59282),  # 15
        (-29.951, d16, None),
        (0.0, 2.0, 1.52),
        (0.0, d18, None),  # 18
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
