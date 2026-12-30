"""Zoom lens, 5 elements, 5.943 to 11.468 mm, f/3.7 to 5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.3  # no value depends on it

POSITIONS = {  # d4, d10
    1: (7.41, 7.75),
    2: (3.96, 9.51),
    3: (1.35, 12.06),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-0.465, -3.25794e-11, 3.11677e-13, 8.29472e-07),
    6: (-0.64, -2.72851e-07, 6.13668e-06, 5.7305e-06),
}  # fmt: skip


def rows(d4, d10):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (24.168, 1.2, 1.7725),  # 1
        (3.625, 1.71, None),
        (5.714, 1.68, 1.7552),
        (10.18, d4, None),
        (0.0, -0.35, None),  # 5
        (3.233, 1.43, 1.58313),
        (6.623, 0.8, 1.80809),
        (3.386, 0.44, None),
        (11.388, 1.55, 1.618),
        (-6.894, d10, None),  # 10
        (0.0, 1.4, 1.51633),
        (0.0, 0.6, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.2, None),  # 14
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
