"""Zoom lens, 6 elements, 28.17 to 90.19 mm, f/3.64 to 9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d6, d9, d11, d13
    1: (6.71, 3.06, 2.6, 1.33, 15.92, 6.391096),
    2: (4.51, 14.08, 6.37, 4.63, 3.66, 38.808095),
    3: (1.51, 0.81, 7.65, 10.58, 2.15, 62.045486),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-0.05789, 6.189e-06, 8.33e-09, 6.659e-11),
    5: (0.219, 1.507e-06, 3.397e-07, -8.543e-09),
    8: (13.23, 2.082e-05, -8.274e-07, 8.719e-08),
    11: (-2.612, -4.988e-05, -1.792e-08, -1.183e-10),
    12: (-0.2825, 3.173e-05, -1.666e-07, 3.858e-10),
}  # fmt: skip


def rows(d2, d4, d6, d9, d11, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (690.43, 1.3, 1.49699),  # 1
        (26.19, d2, None),
        (20.65, 2.3, 1.77249),
        (23.31, d4, None),
        (14.34, 2.5, 1.618),  # 5
        (68.41, d6, None),
        (0.0, 0.99, None),
        (-25.73, 2.8, 1.84665),
        (-161.4, d9, None),
        (1328.46, 4.5, 1.77249),  # 10
        (-16.85, d11, None),
        (-14.43, 1.8, 1.6097),
        (-102.98, d13, None),  # 13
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
