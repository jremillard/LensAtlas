"""Zoom lens, 8 elements, 6 to 18.11 mm, f/2.55 to 4.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.3  # no value depends on it

POSITIONS = {  # d6, d12, d14, d18
    1: (19.86, 5.75, 1.0, 2.567234),
    2: (8.17, 7.4, 7.1, 2.561035),
    3: (0.99, 1.17, 18.5, 2.555933),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -0.000292144, -4.99251e-06, 2.83519e-08, -1.67831e-09),
    10: (0.0, -0.000321502, -9.29779e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d12, d14, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (29.524, 0.8, 1.696797),  # 1
        (7.807, 1.66, None),
        (14.035, 0.8, 1.583126),
        (8.029, 3.78, None),
        (13.601, 1.58, 1.846659),  # 5
        (22.139, d6, None),
        (8.013, 2.08, 1.834807),
        (20.191, 1.33, None),
        (0.0, 0.5, None),
        (7.936, 1.47, 1.7433),  # 10
        (46.561, 0.7, 1.84666),
        (5.622, d12, None),
        (14.854, 1.64, 1.48749),
        (-93.063, d14, None),
        (10.054, 2.3, 1.48749),  # 15
        (42.759, 2.0, None),
        (0.0, 2.61, 1.51633),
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
