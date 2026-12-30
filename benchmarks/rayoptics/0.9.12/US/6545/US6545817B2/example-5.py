"""Zoom projection lens, 11 elements, 17 to 14.4 mm, f/2.36 to 2.15. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.72  # no value depends on it

POSITIONS = {  # d6, d14, d20, d24
    1: (6.79, 5.52, 2.333, 9.066312),
    2: (9.287, 3.505, 1.852, 9.060622),
    3: (12.702, 1.641, 0.3, 9.05491),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.45671, 2.4115e-06, -7.9813e-09, 2.2204e-11, -2.4829e-14),
}  # fmt: skip


def rows(d6, d14, d20, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (55.374, 3.0, 1.5168),  # 1
        (30.942, 0.3, None),
        (26.713, 4.0, 1.5251),
        (17.0, 14.311, None),
        (74.182, 2.0, 1.5168),  # 5
        (21.581, d6, None),
        (30.234, 6.28, 1.7552),
        (-1479.115, 0.3, None),
        (19.976, 6.27, 1.62041),
        (10.521, 10.236, None),  # 10
        (0.0, 1.365, None),
        (41.66, 3.0, 1.7552),
        (22.664, 7.954, 1.5168),
        (-15.965, d14, None),
        (-23.144, 2.0, 1.7552),  # 15
        (49.157, 2.101, None),
        (-122.961, 4.639, 1.62041),
        (-28.986, 1.011, None),
        (78.746, 6.936, 1.62041),
        (-56.38, d20, None),  # 20
        (60.759, 7.653, 1.717),
        (-82.634, 2.0, None),
        (0.0, 21.0, 1.5168),
        (0.0, d24, None),  # 24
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
