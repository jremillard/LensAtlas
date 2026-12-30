"""Zoom lens, 9 elements, 4.12 to 66.48 mm, f/1.65 to 2.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.21  # no value depends on it

POSITIONS = {  # d5, d11, d14, d17
    1: (0.95, 23.716, 7.938, 10.00436),
    2: (23.416, 1.25, 8.939, 9.019752),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (-0.491288, -7.6138e-05, -6.024942e-06, 8.03346e-07, -2.42975e-08),
    13: (-0.908186, -6.54077e-05, 6.23762e-08, -2.94373e-09, -1.30582e-11),
    17: (6.23416, -2.18108e-05, 1.14897e-06, -5.82846e-07, 1.72059e-08),
}  # fmt: skip


def rows(d5, d11, d14, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (47.3049, 1.25, 1.847),  # 1
        (24.99391, 4.9, 1.603),
        (-422.44811, 0.2, None),
        (22.00462, 2.77, 1.697),
        (52.79733, d5, None),  # 5
        (36.64051, 0.6, 1.773),
        (5.72766, 2.897, None),
        (-11.03929, 1.5, 1.53),
        (9.01249, 1.06, None),
        (12.47778, 1.5, 1.847),  # 10
        (82.7761, d11, None),
        (0.0, 1.2, None),
        (14.31644, 3.4, 1.53),
        (-30.92051, d14, None),
        (11.08409, 0.8, 1.847),  # 15
        (5.18699, 5.2, 1.53),
        (-18.46439, d17, None),  # 17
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
print(json.dumps(out))
