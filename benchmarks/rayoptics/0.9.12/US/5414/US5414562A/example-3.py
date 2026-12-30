"""Zoom lens, 12 elements, 5.45 to 56.98 mm, f/1.86 to 2.31. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12  # not given in the patent
EPD = 0.27  # no value depends on it

POSITIONS = {  # d5, d11, d15, d18, d22
    1: (0.5, 19.9, 4.99, 5.73, 2.019726),
    2: (10.88, 9.52, 2.64, 8.08, 1.992673),
    3: (17.8, 2.6, 8.18, 2.55, 2.078214),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (3.3736, 0.00017476, -5.9792e-06, 3.9703e-07, -7.4528e-09),
    18: (-1.6753, 2.9425e-05, -2.8964e-07, -4.5149e-09, -2.5024e-10),
    20: (-1.9349, -7.1472e-06, -2.3537e-06, 9.7145e-08, -1.7924e-10),
}  # fmt: skip


def rows(d5, d11, d15, d18, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (31.726, 0.8, 1.84666),  # 1
        (19.449, 6.3, 1.6968),
        (150.623, 0.15, None),
        (22.062, 3.0, 1.6968),
        (48.434, d5, None),  # 5
        (26.888, 0.6, 1.7725),
        (6.23, 3.35, None),
        (-12.607, 0.6, 1.7725),
        (12.607, 1.0, None),
        (15.126, 1.8, 1.84666),  # 10
        (-104.232, d11, None),
        (19.418, 1.9, 1.58913),
        (-38.954, 0.9, None),
        (-14.261, 1.4, 1.583),
        (-17.088, d15, None),  # 15
        (15.692, 0.7, 1.84666),
        (7.705, 4.8, 1.62299),
        (-19.599, d18, None),
        (-20.0, 1.4, 1.492),
        (-18.082, 1.88, None),  # 20
        (0.0, 4.9, 1.51633),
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
