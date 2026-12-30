"""Zoom lens, 8 elements, 39 to 138 mm, f/5.8 to 12.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d10, d14
    1: (2.26, 3.3, 14.95, 9.298934),
    2: (9.72, 3.3, 7.49, 28.17241),
    3: (12.17, 2.2, 6.14, 37.19164),
    4: (14.01, 0.3, 6.2, 42.64135),
    5: (15.99, 0.3, 4.22, 57.06693),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, 7.0528e-05, -1.9227e-07, 0.0),
    11: (0.0, 7.8954e-05, -1.342e-06, 1.2806e-08),
    12: (0.0, -4.969e-06, -1.0601e-06, 0.0),
}  # fmt: skip


def rows(d4, d7, d10, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (-21.073, 1.2, 1.84666),  # 1
        (-30.778, 0.1, None),
        (35.359, 3.1, 1.48749),
        (-37.978, d4, None),
        (-28.159, 1.0, 1.83481),  # 5
        (11.038, 2.8, 1.80518),
        (56.333, d7, None),
        (13.375, 1.2, 1.84666),
        (9.165, 4.2, 1.58636),
        (-23.493, d10, None),  # 10
        (60.02, 2.8, 1.58547),
        (-105.639, 4.92, None),
        (-9.841, 1.31, 1.72916),
        (-149.853, d14, None),  # 14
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
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
out["bf_5"] = focus(lens)
print(json.dumps(out))
