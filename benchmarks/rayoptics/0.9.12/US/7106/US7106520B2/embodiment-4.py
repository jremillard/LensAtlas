"""Zoom lens, 13 elements, 16.4 to 43.7 mm, f/4 to 5.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.82  # no value depends on it

POSITIONS = {  # d8, d13, d16, d22
    1: (43.42, 2.91, 15.4, 37.04),
    2: (25.68, 6.39, 11.92, 42.09),
    3: (12.45, 11.5, 6.81, 49.5),
    4: (4.59, 16.31, 2.0, 59.63),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (-1.0, -2.49e-05, -1.91e-09, -1.39e-10),
    17: (-1.0, -1.555e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d8, d13, d16, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (35.101, 1.5, 1.76358),  # 1
        (15.95, 9.81, None),
        (-1344.617, 2.31, 1.68759),
        (26.465, 2.08, None),
        (38.777, 2.25, 1.52538),  # 5
        (33.469, 3.9, None),
        (90.02, 2.73, 1.80518),
        (-196.521, d8, None),
        (53.811, 3.73, 1.51455),
        (-47.369, 4.94, None),  # 10
        (33.381, 3.18, 1.48749),
        (-23.149, 1.54, 1.65824),
        (-90.2, d13, None),
        (-46.795, 2.25, 1.80518),
        (-15.008, 1.2, 1.75235),  # 15
        (103.858, d16, None),
        (111.698, 0.2, 1.52972),
        (111.698, 3.98, 1.60618),
        (-30.179, 0.1, None),
        (-259.734, 1.2, 1.79791),  # 20
        (21.132, 5.35, 1.48749),
        (-52.28, d22, None),  # 22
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
print(json.dumps(out))
