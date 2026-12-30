"""Zoom lens, 11 elements, 6.26 to 60.91 mm, f/1.85 to 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.31  # no value depends on it

POSITIONS = {  # d5, d11, d18, d21, d23
    1: (0.7, 19.23, 5.34, 7.48, 0.994551),
    2: (12.16, 7.77, 2.39, 10.42, 1.001679),
    3: (19.18, 0.75, 9.66, 3.15, 0.996328),
}

ASPHERES = {  # surface: K, A4, A6
    12: (-0.243759, -5.03257e-05, -3.0348e-07),
    17: (-0.791694, -6.71555e-05, 0.0),
}  # fmt: skip


def rows(d5, d11, d18, d21, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (34.455, 1.2, 1.84666),  # 1
        (21.767, 4.8, 1.48749),
        (-302.945, 0.2, None),
        (20.075, 3.05, 1.603112),
        (68.71, d5, None),  # 5
        (67.686, 0.7, 1.882997),
        (6.518, 2.55, None),
        (-20.228, 0.6, 1.48749),
        (13.17, 0.75, None),
        (11.499, 1.4, 1.92286),  # 10
        (28.242, d11, None),
        (10.234, 2.7, 1.6935),
        (0.0, 1.3, None),
        (0.0, 2.2, None),
        (57.675, 0.6, 1.84666),  # 15
        (9.699, 0.4, None),
        (14.563, 1.9, 1.583126),
        (-46.395, d18, None),
        (15.479, 2.2, 1.804),
        (-19.786, 0.6, 1.84666),  # 20
        (-300.001, d21, None),
        (0.0, 2.21, 1.51633),
        (0.0, d23, None),  # 23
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
