"""Projection zoom lens for a liquid crystal projector, 13 elements, 48.12 to 62.27 mm, f/1.8 to 2.15. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d15, d23, d27
    1: (14.63, 8.78, 12.87, 1.18, 16.9886),
    2: (8.26, 14.19, 8.49, 6.52, 16.9848),
    3: (1.89, 22.5, 1.97, 11.09, 16.9886),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.000206975, 1.20729e-06, 7.18866e-11, 5.2305e-15, 4.08934e-17),
}  # fmt: skip


def rows(d6, d11, d15, d23, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (102.361, 3.0, 1.49171),  # 1
        (35.435, 32.96, None),
        (-55.529, 2.17, 1.51633),
        (255.488, 0.0, None),
        (255.488, 4.21, 1.84666),  # 5
        (-323.93, d6, None),
        (123.873, 6.6, 1.8061),
        (-121.519, 13.13, None),
        (90.422, 9.1, 1.7859),
        (-49.068, 1.73, 1.84666),  # 10
        (598.244, d11, None),
        (-72.033, 1.73, 1.51633),
        (95.19, 1.69, None),
        (-2351.11, 2.7, 1.69895),
        (-200.332, d15, None),  # 15
        (-348.649, 2.0, 1.80518),
        (111.501, 2.89, None),
        (-254.358, 6.07, 1.6968),
        (-49.217, 2.73, None),
        (-43.515, 2.6, 1.74077),  # 20
        (-76.412, 3.64, None),
        (-3515.09, 8.74, 1.63854),
        (-61.955, d23, None),
        (87.543, 7.61, 1.63854),
        (-2406.365, 14.0, None),  # 25
        (0.0, 45.0, 1.51633),
        (0.0, d27, None),  # 27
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
