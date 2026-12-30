"""Zoom lens, 10 elements, 28.8 to 77.01 mm, f/3.5 to 4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d12, d16, d20
    1: (39.81, 2.34, 17.95, 41.297598),
    2: (11.56, 10.34, 9.95, 49.30565),
    3: (1.01, 18.34, 1.95, 57.318735),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    20: (0.0, 4.54988e-06, 3.91367e-09, 1.11697e-10, -6.30557e-13),
}  # fmt: skip


def rows(d6, d12, d16, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (69.29, 1.8, 1.7725),  # 1
        (26.715, 6.9, None),
        (3674.837, 1.6, 1.7725),
        (37.386, 0.1, None),
        (31.958, 3.9, 1.80518),  # 5
        (69.851, d6, None),
        (62.034, 1.5, 1.84666),
        (25.952, 0.07, None),
        (26.641, 4.0, 1.6968),
        (-110.081, 0.1, None),  # 10
        (31.365, 3.15, 1.6968),
        (-395.214, d12, None),
        (0.0, 1.75, None),
        (-55.195, 2.1, 1.80518),
        (-25.214, 1.3, 1.60311),  # 15
        (38.462, d16, None),
        (78.946, 1.3, 1.80518),
        (26.654, 0.42, None),
        (29.35, 5.0, 1.58313),
        (-44.797, d20, None),  # 20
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
