"""Zoom lens, 12 elements, 22.5 to 78 mm, f/4.1 to 5.67. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d19, d23
    1: (1.87, 9.806, 5.4, 30.67468),
    2: (14.604, 4.189, 1.21, 44.32456),
    3: (21.719, 1.81, 0.77, 48.80653),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    22: (0.0, -7.1856e-05, -2.6052e-07, 2.2685e-10, -1.1743e-11, 1.502e-14),
}  # fmt: skip


def rows(d5, d13, d19, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (105.189, 1.3, 1.8335),  # 1
        (49.269, 6.1, 1.58913),
        (-507.117, 0.1, None),
        (29.478, 4.56, 1.7545),
        (56.439, d5, None),  # 5
        (36.467, 1.1, 1.834),
        (9.278, 5.09, None),
        (-31.258, 1.0, 1.7545),
        (21.659, 0.1, None),
        (16.555, 3.7, 1.7985),  # 10
        (-52.248, 0.92, None),
        (-16.197, 1.3, 1.6968),
        (-46.193, d13, None),
        (0.0, 0.8, None),
        (25.517, 3.35, 1.60311),  # 15
        (-24.538, 0.1, None),
        (24.105, 5.0, 1.51742),
        (-12.147, 1.34, 1.80741),
        (62.656, d19, None),
        (28.821, 4.76, 1.51742),  # 20
        (-17.785, 1.62, None),
        (-128.506, 1.44, 1.8075),
        (33.569, d23, None),  # 23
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
