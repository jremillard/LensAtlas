"""Zoom lens, 18 elements, 29.3 to 131.221 mm, f/4.65 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d13, d17, d23, d32, d34
    1: (0.904, 17.636, 12.958, 4.254, 0.85, 38.573428),
    2: (9.993, 8.859, 6.709, 2.808, 23.058, 38.567637),
    3: (25.421, 3.62, 1.0, 1.0, 40.881, 38.551383),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    22: (0.0, 1.7917e-06, 5.5485e-09, -1.3869e-11, 4.3644e-14),
    31: (0.0, -3.432e-05, -8.0261e-08, 3.2524e-10, -2.8653e-12),
}  # fmt: skip


def rows(d6, d13, d17, d23, d32, d34):
    """Surfaces 1 to 34: radius (0 is flat), thickness, index."""
    return [
        (77.0915, 1.8, 1.80518),  # 1
        (46.7016, 0.48, None),
        (49.2022, 6.77, 1.6968),
        (332.6239, 0.12, None),
        (67.1941, 5.03, 1.497),  # 5
        (-11556.9695, d6, None),
        (-3114.5609, 1.1, 1.834),
        (23.9087, 3.2614, None),
        (140.0742, 1.1, 1.83481),
        (34.4378, 0.15, None),  # 10
        (32.7345, 3.85, 1.84666),
        (-417.8987, 1.1, 1.713),
        (46.3873, d13, None),
        (-26.3954, 1.1, 1.58267),
        (28.6409, 2.8978, 1.80518),  # 15
        (-94.801, 1.65, None),
        (0.0, d17, None),
        (40.7038, 3.09, 1.6516),
        (1497.2437, 0.12, None),
        (30.3708, 5.25, 1.497),  # 20
        (-53.5304, 0.6841, None),
        (-32.6418, 1.85, 1.84666),
        (155.6688, d23, None),
        (25.7399, 6.0, 1.54041),
        (-48.8721, 0.15, None),  # 25
        (29.259, 1.1, 1.834),
        (16.1128, 0.3545, None),
        (17.2694, 2.7546, 1.48749),
        (28.052, 2.3593, 1.7552),
        (66.2395, 1.6735, None),  # 30
        (-172.2618, 1.1, 1.7725),
        (44.3423, d32, None),
        (35.8619, 2.65, 1.56138),
        (41.7893, d34, None),  # 34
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
