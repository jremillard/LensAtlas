"""Zoom lens, 6 elements, 68.2 to 36 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d12
    1: (0.8, 59.261113),
    2: (16.86, 49.425565),
    3: (40.27, 41.858095),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 3.5960602e-07, 4.1911782e-10, 8.261163e-13),
}  # fmt: skip


def rows(d4, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (121.647, 2.0, 1.744),  # 1
        (24.152, 7.0, None),
        (28.562, 4.3, 1.7552),
        (44.012, d4, None),
        (34.035, 3.0, 1.67),  # 5
        (-291.28, 0.15, None),
        (22.42, 2.8, 1.67),
        (82.592, 3.899, None),
        (-118.156, 3.68, 1.75),
        (18.081, 3.6, None),  # 10
        (2547.965, 2.8, 1.70055),
        (-33.806, d12, None),  # 12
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
