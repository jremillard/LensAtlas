"""Projection zoom lens, 11 elements, 1 to 1.66 mm, f/1.71 to 2.11. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d4, d8, d10, d19, d23
    1: (1.422, 1.418, 0.421, 0.034, 0.0013228),
    2: (0.806, 0.781, 1.007, 0.695, 0.0009087704),
    3: (0.613, 0.283, 1.307, 1.084, 0.001356653),
}

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14
    1: (-10.9973, 0.08152, 0.64492, -1.2259, 0.78408, -0.10583, -0.05552, 0.043623, -0.047745, -0.003215, 0.02622, -0.008305),
    2: (0.0, 0.26681, -0.55883, 2.1748, -3.7861, 2.1659, 0.62188, -0.49144, -0.57989, 0.1035, 0.3787, -0.1541),
}  # fmt: skip


def rows(d4, d8, d10, d19, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (-4.094, 0.218, 1.491),  # 1
        (0.0, 0.646, None),
        (-3.853, 0.087, 1.6127),
        (1.687, d4, None),
        (-53.936, 0.264, 1.834),  # 5
        (-4.775, 0.018, None),
        (2.295, 0.199, 1.834),
        (6.036, d8, None),
        (2.485, 0.218, 1.4875),
        (-8.499, d10, None),  # 10
        (-4.32, 0.057, 1.8052),
        (2.214, 0.055, None),
        (8.761, 0.173, 1.8),
        (-2.316, 0.099, None),
        (-1.039, 0.068, 1.8467),  # 15
        (3.425, 0.384, 1.497),
        (-1.424, 0.121, None),
        (27.768, 0.35, 1.8),
        (-1.917, d19, None),
        (3.092, 0.289, 1.603),  # 20
        (-10.948, 0.738, None),
        (0.0, 1.508, 1.5163),
        (0.0, d23, None),  # 23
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
                coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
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
