"""Zoom lens, 12 elements, 10.05 to 30.16 mm, f/2.83 to 3.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.5  # no value depends on it

POSITIONS = {  # d5, d10, d15, d20, d22
    1: (1.0, 14.59, 6.73, 0.0, 10.92311),
    2: (13.36, 2.23, 3.08, 3.64, 10.93525),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (2.7397788, -0.0001504677, -2.68456e-06, 2.754309e-08, -1.8693e-10),
    19: (-0.8031919, -2.140039e-05, 2.638057e-07, -1.364317e-08, 1.950386e-10),
}  # fmt: skip


def rows(d5, d10, d15, d20, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (81.546, 1.5, 1.84665),  # 1
        (25.523, 5.34, 1.51741),
        (-184.673, 0.1, None),
        (23.333, 3.66, 1.834),
        (79.795, d5, None),  # 5
        (92.514, 1.0, 1.834),
        (8.779, 3.74, None),
        (-24.826, 1.1, 1.51741),
        (10.191, 3.23, 1.84665),
        (40.382, d10, None),  # 10
        (0.0, 1.5, None),
        (14.6199, 2.02, 1.8061),
        (-74.075, 1.2, None),
        (-112.977, 2.0, 1.8348),
        (22.474, d15, None),  # 15
        (-38.148, 0.7, 1.84665),
        (20.902, 2.91, 1.62041),
        (-17.498, 0.15, None),
        (20.3252, 2.26, 1.5938),
        (-35.39, d20, None),  # 20
        (0.0, 13.9, 1.5168),
        (0.0, d22, None),  # 22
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
out["fg2"] = None  # this program cannot calculate it
out["fg3"] = None  # this program cannot calculate it
out["fg4"] = None  # this program cannot calculate it
print(json.dumps(out))
