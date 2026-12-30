"""Zoom lens, 9 elements, 18.50 to 53.30 mm, f/3.5 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.93  # no value depends on it

POSITIONS = {  # d10, d19
    1: (38.83, 37.652297),
    2: (2.0, 74.387632),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    10: (0.0, -2.0822e-05, 1.9203e-08, -9.4078e-10, 5.60152e-12, -1.3718e-14),
}  # fmt: skip


def rows(d10, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (444.292, 3.06, 1.69895),  # 1
        (-444.292, 0.1, None),
        (42.708, 1.2, 1.804),
        (15.736, 8.17, None),
        (3776.523, 1.0, 1.6968),  # 5
        (22.22, 1.84, None),
        (31.745, 5.22, 1.6668),
        (-140.405, 0.2, None),
        (64.463, 1.9, 1.52538),
        (62.546, d10, None),  # 10
        (0.0, 0.6, None),
        (54.135, 2.49, 1.58913),
        (-87.008, 0.1, None),
        (18.098, 3.4, 1.51633),
        (304.893, 3.19, None),  # 15
        (-48.503, 5.9, 1.6727),
        (17.164, 1.15, None),
        (37.978, 5.3, 1.51742),
        (-22.94, d19, None),  # 19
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
