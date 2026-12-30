"""Zoom lens, 11 elements, 37.2 to 25.4 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d21, d23
    1: (2.0, 12.469, 9.619, 0.000317),
    2: (35.947, 7.251, 6.749, 0.000458),
    3: (80.115, 3.0, 4.289, 0.000408),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -8.4195e-06, -4.1243e-09, 4.4601e-12, -1.6665e-14),
    19: (0.0, 3.698e-06, 3.7995e-09, -4.7802e-12, 7.5169e-15),
}  # fmt: skip


def rows(d6, d11, d21, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (-166.591, 4.0, 1.62041),  # 1
        (28.156, 8.0, None),
        (76.966, 3.0, 1.493),
        (44.632, 16.0, None),
        (161.635, 7.5, 1.60311),  # 5
        (-73.69, d6, None),
        (366.056, 3.2, 1.80518),
        (75.337, 7.0, 1.713),
        (-102.345, 0.3, None),
        (110.516, 4.5, 1.6968),  # 10
        (211.819, d11, None),
        (0.0, 2.0, None),
        (-54.292, 3.0, 1.7725),
        (62.156, 6.5, 1.80741),
        (-70.275, 38.0, None),  # 15
        (-178.28, 3.5, 1.84666),
        (58.354, 3.8, None),
        (99.748, 7.5, 1.493),
        (-73.718, 0.3, None),
        (96.26, 14.0, 1.4931),  # 20
        (-37.998, d21, None),
        (0.0, 73.0, 1.5168),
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
