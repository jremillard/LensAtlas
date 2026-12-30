"""Camera lens, 11 elements, 33.75 to 33.64 mm, f/1.72 to 1.72. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d13, d21
    1: (11.29, 10.94, 39.13794),
    2: (10.64, 11.74, 38.989505),
    3: (11.6, 10.56, 39.207707),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    17: (3.09216, 1.76602e-05, 8.65801e-09, 1.34333e-11, -5.69195e-14),
}  # fmt: skip


def rows(d10, d13, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (109.427, 2.48, 1.58313),  # 1
        (33.109, 11.02, None),
        (-280.87, 1.98, 1.58313),
        (53.587, 10.14, None),
        (67.837, 6.0, 1.72916),  # 5
        (-223.991, 0.99, None),
        (60.882, 4.04, 1.713),
        (1617.573, 0.2, None),
        (69.321, 2.5, 1.51633),
        (37.128, d10, None),  # 10
        (41.884, 7.14, 1.83481),
        (-52.238, 1.5, 1.6398),
        (38.909, d13, None),
        (0.0, 7.02, None),
        (-18.564, 1.6, 1.80518),  # 15
        (664.345, 3.79, 1.83481),
        (-47.124, 0.46, None),
        (-450.032, 6.07, 1.7725),
        (-26.878, 0.44, None),
        (-49.113, 4.18, 1.7725),  # 20
        (-31.938, d21, None),  # 21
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
