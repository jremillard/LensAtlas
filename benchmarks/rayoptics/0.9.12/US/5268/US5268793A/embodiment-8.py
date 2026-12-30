"""Zoom lens, 10 elements, 52.2 to 5.5 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.28  # no value depends on it

POSITIONS = {  # d5, d11, d12, d20, d22
    1: (23.464, 1.5, 8.7, 1.5, 4.747872),
    2: (18.595, 6.369, 3.069, 7.131, 4.749198),
    3: (1.0, 23.963, 6.026, 4.174, 4.747424),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    20: (0.0, 0.0004485, 8.7324e-06, -6.6098e-07, 3.3684e-08, -6.0241e-10),
}  # fmt: skip


def rows(d5, d11, d12, d20, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (47.447, 1.3, 1.8335),  # 1
        (28.472, 5.1, 1.6968),
        (3410.292, 0.1, None),
        (24.782, 3.0, 1.6968),
        (45.006, d5, None),  # 5
        (44.568, 0.9, 1.7725),
        (6.385, 3.0, None),
        (-51.731, 0.9, 1.7725),
        (32.401, 1.0, None),
        (10.734, 2.0, 1.8335),  # 10
        (15.76, d11, None),
        (0.0, d12, None),
        (11.676, 3.8, 1.60311),
        (48.155, 0.1, None),
        (11.233, 3.2, 1.7725),  # 15
        (28.935, 1.0, None),
        (-2789.789, 0.9, 1.80518),
        (8.788, 1.0, None),
        (8.695, 3.0, 1.713),
        (3328.895, d20, None),  # 20
        (0.0, 3.0, 1.5168),
        (0.0, d22, None),  # 22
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
