"""Zoom lens, 5 elements, 25 to 60 mm, f/4.65 to 8.07. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d6, d9, d11
    1: (10.8276, 0.6, 15.0322, 6.495517),
    2: (9.1237, 1.5754, 10.1355, 21.534332),
    3: (2.9859, 2.2563, 9.2331, 35.536961),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 1.8876e-05, -1.7838e-08, 1.2882e-09, -1.9803e-12),
    5: (0.0, -0.00014851, 6.7327e-07, -5.0872e-08, 1.1489e-09),
    8: (0.0, -8.4242e-06, 8.8403e-07, 1.0016e-08, -2.7367e-11),
    10: (0.0, -1.843e-05, -3.0893e-06, 8.2265e-08, -8.6231e-10),
}  # fmt: skip


def rows(d2, d6, d9, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (-101.2723, 1.32, 1.72916),  # 1
        (36.9731, d2, None),
        (13.0008, 4.3, 1.60342),
        (-109.1495, 0.252, None),
        (-46.8098, 1.25, 1.80518),  # 5
        (16.8896, d6, None),
        (14.1562, 3.5, 1.53172),
        (-13.0706, 0.8, None),
        (0.0, d9, None),
        (-9.3827, 1.8, 1.72916),  # 10
        (-29.8564, d11, None),  # 11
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
