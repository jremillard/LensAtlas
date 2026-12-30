"""Zoom lens, 9 elements, 36.2 to 68 mm, f/2.8 to 3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d15, d17
    1: (42.02, 1.5, 38.047832),
    2: (18.4, 8.55, 38.060103),
    3: (2.0, 17.75, 38.071176),
}

ASPHERES = {  # surface: K, A4, A6, A8
    7: (0.0, 7.164e-07, -2.4221e-09, 7.767e-13),
}  # fmt: skip


def rows(d7, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (64.868, 1.8, 1.83481),  # 1
        (25.51, 8.67, None),
        (787.929, 1.7, 1.6968),
        (110.318, 0.1, None),
        (33.811, 4.15, 1.80518),  # 5
        (57.83, 0.2, 1.58921),
        (57.83, d7, None),
        (38.661, 3.54, 1.7725),
        (-366.963, 2.7, None),
        (25.467, 3.78, 1.7725),  # 10
        (278.523, 0.7, None),
        (-151.105, 7.0, 1.80518),
        (18.09, 6.18, None),
        (776.102, 2.71, 1.62588),
        (-35.587, d15, None),  # 15
        (-397.8, 1.5, 1.51633),
        (397.8, d17, None),  # 17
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
