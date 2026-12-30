"""Zoom lens, 10 elements, 46.6 to 77.2 mm, f/4 to 6.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d14, d20
    1: (13.7, 18.19),
    2: (9.24, 29.06),
    3: (2.12, 57.8),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (0.0, 1.494e-05, 3.467e-08, 7.826e-11),
}  # fmt: skip


def rows(d14, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (86.139, 2.0, 1.67462),  # 1
        (18.75, 5.45, None),
        (183.47, 2.6, 1.49),
        (-189.958, 0.1, None),
        (50.422, 3.2, 1.67869),  # 5
        (100.237, 5.38, None),
        (19.345, 3.2, 1.67979),
        (25.567, 10.72, None),
        (33.918, 3.25, 1.51633),
        (-34.653, 1.4, 1.80518),  # 10
        (429.717, 1.0, None),
        (-296.889, 2.2, 1.73077),
        (-30.123, 1.2, None),
        (0.0, d14, None),
        (-87.078, 3.7, 1.6),  # 15
        (-25.061, 1.22, None),
        (-42.796, 1.6, 1.78),
        (-116.511, 4.94, None),
        (-18.877, 2.0, 1.7725),
        (-79.612, d20, None),  # 20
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
