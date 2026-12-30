"""Zoom lens, 8 elements, 5.93 to 16.78 mm, f/2.57 to 4.37. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.3  # no value depends on it

POSITIONS = {  # d6, d14, d16, d18
    1: (19.122, 3.702, 4.682, 1.001265),
    2: (7.794, 9.038, 4.621, 1.001075),
    3: (1.5, 19.126, 3.181, 1.00076),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    4: (0.0, -0.000278493, -4.57252e-06, 2.85397e-07, -1.90695e-08, 5.07288e-10, -1.90194e-12, -1.68241e-13, 2.3137e-15),
    8: (0.0, -8.54569e-05, -3.6018e-07, -3.63648e-08, 9.61335e-10, 0.0, 0.0, 0.0, 0.0),
    14: (0.0, 0.000167112, 6.29478e-06, -3.96383e-07, 2.14222e-08, 0.0, 0.0, 0.0, 0.0),
    15: (0.0, -1.51122e-05, 2.94709e-06, -1.16281e-07, 2.05071e-09, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d14, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (29.662, 1.2, 1.7725),  # 1
        (8.256, 2.33, None),
        (26.681, 1.2, 1.8061),
        (8.434, 2.86, None),
        (16.288, 2.46, 1.76182),  # 5
        (0.0, d6, None),
        (0.0, 1.0, None),
        (8.987, 1.83, 1.7725),
        (32.778, 1.7, None),
        (13.503, 2.76, 1.84666),  # 10
        (5.0, 2.57, 1.48749),
        (12.108, 0.3, None),
        (28.558, 1.52, 1.60311),
        (-30.794, d14, None),
        (17.395, 1.77, 1.58913),  # 15
        (73.084, d16, None),
        (0.0, 1.98, 1.5168),
        (0.0, d18, None),  # 18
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
