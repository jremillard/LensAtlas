"""Zoom lens, 9 elements, 18.50 to 53.30 mm, f/3.5 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.92  # no value depends on it

POSITIONS = {  # d10, d19
    1: (39.0, 37.410674),
    2: (2.0, 74.974282),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    10: (0.0, -2.1102e-05, 2.74e-08, -9.2284e-10, 5.2448e-12, -1.2658e-14),
}  # fmt: skip


def rows(d10, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (407.941, 3.06, 1.69895),  # 1
        (-407.941, 0.1, None),
        (48.376, 1.2, 1.7859),
        (16.417, 8.72, None),
        (1198.213, 1.0, 1.6968),  # 5
        (21.285, 2.09, None),
        (32.387, 4.97, 1.6727),
        (-159.85, 0.2, None),
        (67.012, 1.9, 1.52538),
        (69.759, d10, None),  # 10
        (0.0, 0.6, None),
        (53.885, 3.38, 1.58913),
        (-90.697, 1.33, None),
        (18.647, 4.68, 1.51633),
        (3977.679, 2.34, None),  # 15
        (-50.466, 6.0, 1.6727),
        (17.241, 1.05, None),
        (37.628, 5.27, 1.51742),
        (-24.635, d19, None),  # 19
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
