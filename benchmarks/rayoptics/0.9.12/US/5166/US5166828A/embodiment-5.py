"""Zoom lens, 10 elements, 39.33 to 101.33 mm, f/3.7 to 8.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d14, d20
    1: (5.561, 12.595, 7.838501),
    2: (11.525, 6.632, 24.935203),
    3: (15.737, 2.419, 51.866252),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, 6.6366e-05, 4.2721e-09, 1.1864e-08, -7.4229e-11),
}  # fmt: skip


def rows(d4, d14, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (24.519, 1.08, 1.80518),  # 1
        (20.507, 0.5, None),
        (15.816, 3.21, 1.48749),
        (37.123, d4, None),
        (0.0, 1.65, None),  # 5
        (-16.44, 0.88, 1.6968),
        (347.125, 0.2, None),
        (15.296, 3.76, 1.58362),
        (17.735, 1.2, None),
        (60.199, 1.69, 1.5725),  # 10
        (-44.941, 0.2, None),
        (37.393, 1.0, 1.76182),
        (19.215, 4.01, 1.6516),
        (-21.697, d14, None),
        (-24.68, 2.29, 1.84666),  # 15
        (-18.05, 0.2, None),
        (-20.99, 1.51, 1.6968),
        (-376.759, 2.3, None),
        (-31.73, 1.76, 1.6516),
        (361.542, d20, None),  # 20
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
print(json.dumps(out))
