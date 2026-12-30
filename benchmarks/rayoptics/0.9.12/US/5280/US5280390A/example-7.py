"""Zoom lens, 8 elements, 25.82 to 48.7 mm, f/3.9 to 7.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d15
    1: (8.5, 8.69528),
    2: (1.973, 36.535811),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, 2.1526709e-05, 1.5131036e-07, 2.7716102e-09),
    9: (0.0, 7.3223433e-05, 6.8860501e-07, -7.8205791e-09),
}  # fmt: skip


def rows(d9, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (238.699, 1.7, 1.73077),  # 1
        (10.401, 3.177, None),
        (17.035, 5.1, 1.68893),
        (638.388, 4.466, None),
        (20.575, 3.746, 1.48749),  # 5
        (-9.248, 1.37, 1.84666),
        (-13.285, 2.237, None),
        (-18.548, 1.4, 1.58913),
        (-14.433, d9, None),
        (-18.92, 2.374, 1.80518),  # 10
        (-13.583, 3.826, None),
        (-10.918, 1.35, 1.834),
        (-21.742, 1.101, None),
        (-17.036, 1.4, 1.834),
        (-48.906, d15, None),  # 15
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
print(json.dumps(out))
