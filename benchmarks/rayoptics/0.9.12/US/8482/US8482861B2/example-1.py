"""Zoom lens, 7 elements, 3.66 to 14.2 mm, f/2.82 to 5.96. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.18  # no value depends on it

POSITIONS = {  # d4, d10, d12, d14
    1: (14.08, 1.32, 1.27, 3.29),
    2: (3.28, 2.57, 7.4, 2.53),
    3: (1.28, 2.38, 14.39, 2.34),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.16473, 0.000614057, 1.43063e-05, -4.22062e-07, 8.26115e-09),
    3: (-0.81106, 0.000111238, 5.60552e-06, -1.86803e-07, 3.88923e-09),
    5: (0.147932, 5.61479e-05, 4.26195e-05, -7.63667e-06, 9.7079e-07),
    9: (-154.019, -0.00243592, -0.00013408, 1.38647e-05, -2.19415e-06),
    13: (0.0, -0.00011287, 3.87531e-06, -1.09143e-07, 3.02799e-09),
}  # fmt: skip


def rows(d4, d10, d12, d14):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (55.748, 1.05, 1.864),  # 1
        (4.639, 2.79, None),
        (9.982, 1.5, 2.10225),
        (15.905, d4, None),
        (5.263, 1.56, 1.7725),  # 5
        (-125.715, 0.61, None),
        (-9.506, 0.8, 1.84666),
        (33.292, 1.0, None),
        (37.457, 1.03, 1.59201),
        (-6.58, d10, None),  # 10
        (-85.645, 0.8, 1.8061),
        (13.856, d12, None),
        (18.432, 1.4, 1.7725),
        (-52.076, d14, None),
        (0.0, 0.3, 1.51633),  # 15
        (0.0, 0.62, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.49, None),  # 18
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
