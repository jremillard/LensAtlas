"""Zoom lens, 6 elements, 35 to 70 mm, f/4.6 to 6.58. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d12
    1: (32.119, 36.49117),
    2: (14.747, 45.576642),
    3: (2.466, 58.422527),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-0.2177, -1.243e-06, 2.0857e-09, -1.9934e-11),
    6: (0.0, -2.2122e-06, -7.4253e-09, 2.4774e-10),
    11: (0.0, -0.00037379, -3.3626e-07, -4.7026e-09),
    12: (0.0, -0.00026163, 5.7877e-07, 3.5854e-09),
}  # fmt: skip


def rows(d4, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (240.681, 1.8, 1.8061),  # 1
        (21.536, 6.92, None),
        (31.216, 3.92, 1.80518),
        (65.55, d4, None),
        (0.0, 1.0, None),  # 5
        (15.092, 6.07, 1.58313),
        (-24.326, 1.5, 1.74077),
        (-168.628, 5.68, None),
        (-53.269, 1.8, 1.72916),
        (-120.302, 4.56, None),  # 10
        (-113.674, 1.8, 1.49241),
        (88.971, d12, None),  # 12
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
