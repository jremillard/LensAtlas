"""Zoom lens, 9 elements, 52.2 to 5.5 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.27  # no value depends on it

POSITIONS = {  # d5, d11, d12, d18, d20
    1: (23.002, 1.5, 8.7, 1.5, 3.26669),
    2: (19.218, 5.283, 4.156, 6.044, 3.266525),
    3: (1.001, 23.501, 5.693, 4.507, 3.266416),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    14: (0.0, 0.00018675, -4.3673e-06, 2.7905e-07, -8.2852e-09, 8.8209e-11),
    18: (0.0, -2.2193e-05, 7.1876e-06, -6.6877e-07, 3.3669e-08, -6.0198e-10),
}  # fmt: skip


def rows(d5, d11, d12, d18, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (51.883, 1.3, 1.8335),  # 1
        (29.25, 5.5, 1.6968),
        (-1422.839, 0.1, None),
        (24.355, 3.0, 1.6968),
        (47.58, d5, None),  # 5
        (43.604, 0.9, 1.7725),
        (6.523, 3.0, None),
        (-38.389, 0.9, 1.7725),
        (28.171, 1.0, None),
        (12.3, 2.0, 1.8335),  # 10
        (23.245, d11, None),
        (0.0, d12, None),
        (11.273, 4.0, 1.67),
        (-45.381, 4.6, None),
        (57.525, 0.9, 1.84666),  # 15
        (7.444, 1.0, None),
        (9.288, 5.0, 1.713),
        (-21.777, d18, None),
        (0.0, 3.0, 1.5168),
        (0.0, d20, None),  # 20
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
