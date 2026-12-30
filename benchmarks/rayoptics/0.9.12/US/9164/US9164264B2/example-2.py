"""Projection zoom lens, 15 elements, 1 to 1.25 mm, f/1.81. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d8, d10, d13, d15, d26, d30
    1: (0.721, 1.386, 0.343, 0.47, 0.025, 0.0007722924),
    2: (0.53, 1.202, 0.536, 0.245, 0.43, 0.0002677158),
    3: (0.4457, 1.092, 0.6646, 0.1053, 0.6354, -0.0003588099),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12
    3: (8122.87487, -0.06729, 0.2771, -0.03035, -0.17821, 0.06165, 0.0808, -0.03108, -0.03643, 0.02735, -0.00542),
    4: (1.72812, -0.05444, 0.22017, 0.1171, -0.358, 0.15932, 0.05686, -0.01888, -0.03099, 0.0098, 0.0008),
}  # fmt: skip


def rows(d8, d10, d13, d15, d26, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (2.988, 0.184, 1.8052),  # 1
        (1.912, 0.43, None),
        (150.735, 0.255, 1.491),
        (5.231, 0.211, None),
        (2.431, 0.153, 1.618),  # 5
        (1.416, 0.96, None),
        (-2.453, 0.092, 1.497),
        (4.129, d8, None),
        (33.285, 0.476, 1.804),
        (-3.093, d10, None),  # 10
        (2.892, 0.715, 1.5955),
        (-1.859, 0.125, 1.8467),
        (-2.899, d13, None),
        (-3.452, 0.102, 1.5317),
        (2.579, d15, None),  # 15
        (2.628, 0.357, 1.5955),
        (-10.126, 0.472, None),
        (5.469, 0.068, 1.762),
        (1.764, 0.081, None),
        (4.069, 0.26, 1.497),  # 20
        (-2.674, 0.206, None),
        (-1.251, 0.077, 1.8),
        (3.129, 0.439, 1.497),
        (-1.758, 0.276, None),
        (12.675, 0.497, 1.497),  # 25
        (-1.863, d26, None),
        (4.301, 0.315, 1.7859),
        (-13.68, 0.973, None),
        (0.0, 1.525, 1.5163),
        (0.0, d30, None),  # 30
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
