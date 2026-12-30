"""Zoom projector lens 97 to 187 mm, F/4.7, with plastic aspheres, for a flat display. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d15
    1: (102.3759, 1.1197),
    2: (7.0, 96.4956),
    3: (41.2284, 39.076),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.0, 2.9965e-07, 2.8973e-11, 1.3936e-14, -8.9923e-18, 2.9474e-21, -1.1117e-25),
    4: (-1.0, -6.887e-07, 8.041e-11, 4.2015e-14, -4.7154e-17, -3.2149e-21, 1.5225e-24),
    5: (0.0, -3.5344e-07, 2.0136e-10, -3.6244e-14, -4.3459e-18, -3.7854e-21, 1.2806e-24),
    8: (0.0, -1.2643e-07, -9.5958e-12, -3.1636e-15, 5.7683e-18, -3.2113e-21, 2.2571e-25),
    14: (0.0, -3.8316e-07, -3.6409e-11, -1.2259e-14, -1.4381e-18, 2.2317e-21, -7.5346e-25),
}  # fmt: skip


def rows(d7, d15):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.11596, None),  # 1
        (132.1436, 8.3, 1.49354),
        (57.8077, 49.07854, None),
        (-83.7485, 5.0, 1.49354),
        (772.3318, 0.33552, None),  # 5
        (206.9599, 11.09166, 1.7343),
        (-924.9597, d7, None),
        (95.0301, 21.5, 1.49354),
        (-248.3701, 30.78008, None),
        (-88.5629, 8.6, 1.7343),  # 10
        (338.0039, 0.3, None),
        (212.3057, 29.2026, 1.64128),
        (-83.6662, 0.3, None),
        (3349.2141, 9.5, 1.49354),
        (-747.2829, d15, None),  # 15
        (0.0, 5.0, 1.52458),
        (0.0, -100.0, None),
        (0.0, 274.9989, None),  # 18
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
