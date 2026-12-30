"""Zoom lens for a digital still camera, 5.12-15.36 mm, f/2.72-4.81, table 14. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.26  # no value depends on it

POSITIONS = {  # d6, d14, d16, d18
    1: (18.499, 3.411, 1.808, 1.926262),
    2: (7.977, 8.059, 1.808, 1.91816),
    3: (1.893, 16.078, 1.808, 1.934112),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.465564, -0.000351504, -5.53578e-06, 7.4415e-08, -7.19935e-09),
    8: (-0.0637138, -0.000145258, -2.69365e-06, 1.33203e-07, -6.58408e-09),
    14: (0.0, 0.000749376, 1.30216e-05, 2.17091e-06, -7.28146e-08),
}  # fmt: skip


def rows(d6, d14, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (15.215, 1.024, 1.7725),  # 1
        (5.875, 2.195, None),
        (39.59, 1.05, 1.60602),
        (8.509, 2.423, None),
        (13.275, 1.92, 1.74077),  # 5
        (56.498, d6, None),
        (0.0, 0.896, None),
        (7.399, 2.176, 1.60602),
        (0.0, 1.168, None),
        (11.355, 1.92, 1.6968),  # 10
        (-89.845, 0.896, 1.80518),
        (6.983, 0.479, None),
        (19.623, 2.048, 1.60602),
        (1279.999, d14, None),
        (33.561, 1.536, 1.5168),  # 15
        (-33.561, d16, None),
        (0.0, 3.37, 1.5168),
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
