"""Zoom lens, 5 elements, 22.72 to 88.78 mm, f/5.75 to 11. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9, d11
    1: (3.64, 8.064, 7.252454),
    2: (12.052, 1.702, 37.026107),
    3: (13.122, 0.501, 55.658006),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, -0.00088959678, -3.2856926e-05, -1.895191e-06, 1.7548275e-07, 0.0),
    7: (0.0, -4.0120682e-05, -2.9747786e-05, 8.9205413e-07, 5.0419073e-08, 0.0),
    10: (-11.4224, -0.00098396692, 1.0588221e-05, 5.3489966e-07, -1.7319123e-08, 1.4755649e-10),
    11: (0.0, -0.00098107264, 2.1966925e-05, -2.5160208e-07, 1.1214462e-09, 0.0),
}  # fmt: skip


def rows(d4, d9, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (-24.253, 0.9, 1.84666),  # 1
        (-31.498, 0.1, None),
        (10.769, 2.6, 1.48749),
        (25.772, d4, None),
        (0.0, 1.111, None),  # 5
        (-12.34, 1.319, 1.84506),
        (-13.536, 1.0, None),
        (-14.468, 2.2, 1.60738),
        (-6.263, d9, None),
        (-20.164, 0.9, 1.691),  # 10
        (19.844, d11, None),  # 11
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
