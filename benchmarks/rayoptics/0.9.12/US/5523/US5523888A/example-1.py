"""Zoom lens, 14 elements, 28.84 to 101.49 mm, f/3.8 to 8.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d20, d26
    1: (7.01, 2.6, 11.91, 6.999789),
    2: (2.78, 12.83, 5.81, 22.64976),
    3: (0.2, 23.25, 0.75, 49.11244),
}

ASPHERES = {  # surface: K, A4, A6, A8
    20: (-0.2876, 1.41e-05, -3.293e-08, -1.524e-09),
}  # fmt: skip


def rows(d6, d11, d20, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (-97.4, 1.3, 1.7725),  # 1
        (31.81, 1.16, None),
        (55.44, 1.2, 1.713),
        (28.39, 0.88, None),
        (28.0, 2.6, 1.80518),  # 5
        (109.66, d6, None),
        (32.52, 0.9, 1.84666),
        (17.67, 2.5, 1.48749),
        (95.9, 0.3, None),
        (30.71, 2.8, 1.618),  # 10
        (-50.14, d11, None),
        (-17.18, 0.87, 1.64769),
        (-66.48, 1.1, None),
        (0.0, 1.1, None),
        (-121.4, 0.8, 1.48749),  # 15
        (28.56, 2.68, 1.84666),
        (-46.26, 3.2, None),
        (43.2, 1.1, 1.84666),
        (12.23, 5.6, 1.58313),
        (-22.17, d20, None),  # 20
        (-48.29, 3.6, 1.84666),
        (-19.52, 0.15, None),
        (-22.6, 1.3, 1.8061),
        (-218.09, 3.56, None),
        (-20.01, 1.5, 1.7859),  # 25
        (-415.6, d26, None),  # 26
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
